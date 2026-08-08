#!/usr/bin/env python3
"""校验 Moving Box Index 静态站的页面、公开事实、链接与隐私边界。"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PAGES = [ROOT / "index.html", ROOT / "privacy" / "index.html", ROOT / "support" / "index.html"]
CONTACT = "dylan120liu@gmail.com"
COPYRIGHT = "© 2026 Dylan Liu"
REQUIRED = {
    ROOT / "index.html": ["Moving Box Index", CONTACT, COPYRIGHT, "US$14.99", "Lifetime Unlock"],
    ROOT / "privacy" / "index.html": ["Moving Box Index", CONTACT, COPYRIGHT, "StoreKit", "not upload"],
    ROOT / "support" / "index.html": ["Moving Box Index", CONTACT, COPYRIGHT, "Restore Purchases", "Apple Support"],
}
FORBIDDEN_RELEASE_CLAIMS = ["RoomPlan scanning is available", "iCloud backup is available", "real-time sync"]


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in {"a", "link"}:
            values = dict(attrs)
            target = values.get("href")
            if target:
                self.links.append(target)


def resolve_local_link(page: Path, href: str) -> Path | None:
    parsed = urlparse(href)
    if parsed.scheme or parsed.netloc or href.startswith("#"):
        return None
    target = (page.parent / parsed.path).resolve()
    if parsed.path.endswith("/") or target.is_dir():
        target /= "index.html"
    return target


for page in PAGES:
    content = page.read_text(encoding="utf-8")
    lowered = content.lower()
    for value in REQUIRED[page]:
        if value not in content:
            raise SystemExit(f"{page.relative_to(ROOT)} 缺少已确认事实：{value}")
    if "placeholder" in lowered or "todo" in lowered:
        raise SystemExit(f"{page.relative_to(ROOT)} 包含占位文本")
    for claim in FORBIDDEN_RELEASE_CLAIMS:
        if claim.lower() in lowered:
            raise SystemExit(f"{page.relative_to(ROOT)} 宣称尚未发布能力：{claim}")
    parser = LinkParser()
    parser.feed(content)
    for href in parser.links:
        target = resolve_local_link(page, href)
        if target is not None and not target.exists():
            raise SystemExit(f"{page.relative_to(ROOT)} 的链接不存在：{href}")

print("Moving Box Index static site validation passed")
