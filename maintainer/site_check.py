"""Check local output files and anchors after the strict MkDocs build."""

import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if "id" in data:
            self.ids.add(data["id"])
        for name in ("href", "src"):
            if name in data:
                self.links.append(data[name])


def check(root, mount="/UGData/"):
    pages = {}
    for path in root.rglob("*.html"):
        content = path.read_text(encoding="utf-8")
        if any(
            token in content
            for token in ("C:/Users/", "C:\\Users\\", "ghp_", "-----BEGIN " + "PRIVATE KEY-----")
        ):
            raise ValueError(f"Private path or credential pattern in {path}")
        page = Page()
        page.feed(content)
        pages[path.resolve()] = page
    errors = []
    count = 0
    for source, page in pages.items():
        for link in page.links:
            parsed = urlsplit(link)
            if parsed.scheme or parsed.netloc:
                continue
            count += 1
            if parsed.path.startswith("/"):
                local = unquote(parsed.path)
                if local.startswith(mount):
                    local = local[len(mount) :]
                target = (root / local.lstrip("/")).resolve()
            else:
                target = (source.parent / unquote(parsed.path)).resolve() if parsed.path else source
            if target.is_dir():
                target /= "index.html"
            if not target.is_relative_to(root.resolve()) or not target.exists():
                errors.append(f"{source.name} -> {link}")
            elif (
                parsed.fragment
                and target in pages
                and unquote(parsed.fragment) not in pages[target].ids
            ):
                errors.append(f"{source.name} -> missing anchor {link}")
    if errors:
        raise ValueError("\n".join(errors))
    print(len(pages), "HTML pages;", count, "internal links and resources verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path, nargs="?", default=Path("site"))
    parser.add_argument("--mount", default="/UGData/")
    args = parser.parse_args()
    check(args.site, args.mount)
