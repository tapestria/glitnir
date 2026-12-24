"""Build the FAQ structured data of the questions page from its visible text."""

import html
import json
import re

_QUESTION = re.compile(r"<h2[^>]*>(.*?)</h2>(.*?)(?=<h2|\Z)", re.DOTALL)


def _text(fragment):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", fragment)).split())


def on_page_content(content, page, **kwargs):
    if page.file.src_uri != "questions.md":
        return content
    faq = {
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
    data = json.dumps(faq, ensure_ascii=False).replace("<", "\\u003c")
    return f'{content}\n<script type="application/ld+json">{data}</script>'
