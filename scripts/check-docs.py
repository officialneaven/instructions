#!/usr/bin/env python3
"""Read-only validation of active Markdown/HTML, links and preserved archives."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("doc_sync", ROOT / "scripts/sync-md-html.py")
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)


class Page(HTMLParser):
    def __init__(self, source: str):
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.links: list[str] = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "a" and values.get("href"):
            self.links.append(values["href"])
        if tag in {"img", "script"} and values.get("src"):
            self.links.append(values["src"])
        if tag == "link" and values.get("href"):
            self.links.append(values["href"])


def main() -> int:
    errors: list[str] = []
    pages: dict[Path, Page] = {}
    active = [Path(path) for path in sync.all_md()]
    link_count = 0

    def label(path: Path) -> str:
        try:
            return path.relative_to(ROOT).as_posix()
        except ValueError:
            return str(path)

    for source in active:
        target = source.with_suffix(".html")
        if not target.is_file():
            errors.append(f"Missing render: {label(target)}")
            continue
        html = target.read_text(encoding="utf-8")
        rendered = sync.markdown.markdown(
            source.read_text(encoding="utf-8"), extensions=["tables", "fenced_code", "toc"]
        )
        rendered = rendered.replace('<table>', '<div class="table-scroll"><table>')
        rendered = rendered.replace('</table>', '</table></div>')
        body = re.search(r'<div class="meta">.*?</div>\n(.*)\n</div></body></html>\s*$', html, re.S)
        if body is None or body.group(1) != rendered:
            errors.append(f"Stale HTML body: {label(target)}")
        if f"<style>{sync.CSS}</style>" not in html:
            errors.append(f"Stale HTML style: {label(target)}")
        pages[target.resolve()] = Page(html)

    for source, page in list(pages.items()):
        for href in page.links:
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            link_count += 1
            target = (source.parent / unquote(url.path)).resolve() if url.path else source
            if not target.is_file():
                errors.append(f"Broken local link: {label(source)} -> {href}")
                continue
            if url.fragment and target.suffix.lower() == ".html":
                if target not in pages:
                    pages[target] = Page(target.read_text(encoding="utf-8"))
                if unquote(url.fragment) not in pages[target].ids:
                    errors.append(f"Missing anchor: {label(source)} -> {href}")

    skills = [ROOT / "docs/plan/architect/skills"]
    skills += [ROOT / "docs/execute" / role / "skills" for role in (
        "BA", "DataAgent", "BEAgent", "FEAgent", "QCAgent", "SecurityAgent", "PlatformAgent"
    )]
    for folder in skills:
        if not (folder / "README.md").is_file():
            errors.append(f"Missing skills entry: {label(folder)}")

    manifests = [ROOT / "-old/archive-manifest.json"]
    manifests += sorted((ROOT / "-old").glob("*-skills-manifest.json"))
    archive_count = 0
    adaptation_count = 0
    for manifest_path in manifests:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
        for record in manifest["files"]:
            archive_count += 1
            archived = ROOT / record["archived"]
            if not archived.is_file() or hashlib.sha256(archived.read_bytes()).hexdigest() != record["sha256"]:
                errors.append(f"Archive checksum mismatch: {record['archived']}")
            for reference in record.get("active_references", []):
                adaptation_count += 1
                if not (ROOT / reference).is_file():
                    errors.append(f"Missing adaptation: {reference}")
    references = json.loads((ROOT / "-old/active-reference-map.json").read_text(encoding="utf-8-sig"))
    for record in references:
        for key in ("archived_source", "active_reference"):
            if not (ROOT / record[key]).is_file():
                errors.append(f"Missing reference: {record[key]}")

    print(f"Checked {len(active)} Markdown/HTML pairs, {link_count} local links, "
          f"{len(skills)} skills entries, {archive_count} archive hashes, "
          f"{len(references)} original reference mappings, {adaptation_count} adaptation mappings.")
    for error in errors:
        print(f"ERROR: {error}")
    print(f"{'FAIL' if errors else 'PASS'}: {len(errors)} error(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
