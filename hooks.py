"""Build the gallery of battle maps, the row of buttons for each app where Glitnir can be added, and the
structured data of the pages that have some."""

import html
import json
import pathlib
import posixpath
import re
import sys

import yaml
from mkdocs.exceptions import PluginError

sys.path.insert(0, str(pathlib.Path(__file__).parent))

from gallery import build as gallery  # noqa: E402

_STORES = pathlib.Path(__file__).parent / "stores.yml"
_STORES_HERE = "<!-- stores -->"
# What a button says and how it looks, by the store's status.
_BUTTONS = {
    "listed": ("Add to {}", ".button .primary"),
    "by-hand": ("Set up in {}", ".button .primary"),
    "untested": ("{}", ".button"),
}
_maps = {}  # the entry of each map in gallery/maps.yml, by the address of its page
_QUESTION = re.compile(r"<h2[^>]*>(.*?)</h2>(.*?)(?=<h2|\Z)", re.DOTALL)


def _text(fragment):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", fragment)).split())


def _faq(content):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": _text(question),
                "acceptedAnswer": {"@type": "Answer", "text": _text(answer)},
            }
            for question, answer in _QUESTION.findall(content)
        ],
    }


def _stores(address):
    """The row of buttons, for the page with this address."""
    lines = []
    for store in yaml.safe_load(_STORES.read_text("utf-8")):
        name, link, status = (store.get(key) for key in ("name", "link", "status"))
        if not name or status not in _BUTTONS or not re.match(r"https://|[\w/-]+\.md#", link or ""):
            raise PluginError(
                f"stores.yml: {store} needs a name, a link (https://... or PAGE.md#HEADING) and one "
                f"of these as its status: {', '.join(_BUTTONS)}"
            )
        text, look = _BUTTONS[status]
        if "://" not in link:
            link = posixpath.relpath(link, posixpath.dirname(address) or ".")
        lines.append(f"- [{text.format(name)}]({link}){{ {look} }}")
    start = '<nav class="stores" aria-label="Add Glitnir to your AI app" markdown="1">'
    return "\n".join((start, "", *lines, "", "</nav>"))


def on_files(files, config):
    _maps.clear()
    _maps.update(gallery.add_files(files, config))
    return files


def on_nav(nav, config, files):
    # A map isn't in the menu. As a child of the overview it still lights up the overview's tab.
    overview = files.get_file_from_path(gallery.OVERVIEW).page
    for address in _maps:
        files.get_file_from_path(address).page.parent = overview
    return nav


def on_page_markdown(markdown, page, **kwargs):
    if _STORES_HERE in markdown:
        return markdown.replace(_STORES_HERE, _stores(page.file.src_uri))
    return markdown


def on_page_content(content, page, config, **kwargs):
    address = page.file.src_uri
    if address == "questions.md":
        found = _faq(content)
    elif address in _maps:
        found = gallery.structured_data(_maps[address], page, config)
    else:
        return content
    data = json.dumps(found, ensure_ascii=False).replace("<", "\\u003c")
    return f'{content}\n<script type="application/ld+json">{data}</script>'
