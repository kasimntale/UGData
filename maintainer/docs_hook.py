"""Use root community documents on the site without maintaining duplicate copies."""

from pathlib import Path


def on_pre_build(config):
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from maintainer.documentation import generate

    generate(check=True)


def on_page_markdown(markdown, page, config, files):
    roots = {
        "contributing.md": "CONTRIBUTING.md",
        "security.md": "SECURITY.md",
        "changelog.md": "CHANGELOG.md",
    }
    if page.file.src_uri in roots:
        original = Path(roots[page.file.src_uri]).read_text(encoding="utf-8")
        return original.replace("](docs/", "](")
    return markdown
