"""Build the gallery of battle maps, and the structured data of the pages that have some."""

import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))

from gallery import build as gallery  # noqa: E402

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
