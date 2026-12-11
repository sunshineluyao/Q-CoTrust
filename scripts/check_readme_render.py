"""Verify linked PNG buttons and tables in a GitHub-rendered project page."""

import posixpath
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class RenderedPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.href = ""
        self.images = {}
        self.tables = 0

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "a":
            self.href = values.get("href", "")
        elif tag == "img" and self.href:
            src = values.get("data-canonical-src") or values.get("src", "")
            self.images[values.get("alt", "")] = (src, self.href)
        elif tag == "table":
            self.tables += 1

    def handle_endtag(self, tag):
        if tag == "a":
            self.href = ""


def relative_path(path, page):
    if not path:
        return page.as_posix()
    return posixpath.normpath(posixpath.join(page.parent.as_posix(), path))


def points_to(rendered, markdown, page):
    actual, expected = urlsplit(rendered), urlsplit(markdown)
    if expected.netloc:
        return actual == expected
    if actual.fragment.removeprefix("user-content-") != expected.fragment:
        return False
    target = relative_path(expected.path, page)
    actual_path = unquote(actual.path)
    if actual.netloc or actual_path.startswith("/"):
        return (actual.netloc in {"", "github.com", "raw.githubusercontent.com", "media.githubusercontent.com"}
                and actual_path.endswith("/" + target))
    return relative_path(actual_path, page) == target


def check(page, rendered):
    source = page.read_text(encoding="utf-8")
    parsed = RenderedPage()
    parsed.feed(rendered.read_text(encoding="utf-8"))
    buttons = re.findall(r"\[!\[([^\]]+)\]\(([^()\s]*button-[\w-]+\.png)\)\]\(([^()\s]+)\)", source)
    if not buttons:
        raise ValueError(f"{page} has no Markdown navigation buttons")
    for alt, src, dest in buttons:
        actual_src, actual_dest = parsed.images.get(alt, ("", ""))
        with (page.parent / src).open("rb") as png:
            if png.read(8) != b"\x89PNG\r\n\x1a\n":
                raise ValueError(f"{page}: {src} is not a PNG")
        if not points_to(actual_src, src, page):
            raise ValueError(f"{page}: the image for {alt!r} did not resolve to {src}")
        if not points_to(actual_dest, dest, page):
            raise ValueError(f"{page}: the link for {alt!r} did not resolve to {dest}")
    separators = re.findall(r"^\|\s*:?-{3,}:?\s*\|.*$", source, re.MULTILINE)
    if parsed.tables < len(separators):
        raise ValueError(f"{page}: only {parsed.tables} of {len(separators)} Markdown tables rendered")
    print(f"{page}: {len(buttons)} linked PNG buttons and {len(separators)} Markdown tables verified")


if __name__ == "__main__":
    check(Path(sys.argv[1]), Path(sys.argv[2]))
