# c:\Users\User\Downloads\VPN\libernet_github_promo\scripts\update_status.py
from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOW = datetime.now(timezone.utc)
STAMP = NOW.strftime("%Y-%m-%d %H:%M UTC")
DATE_ONLY = NOW.strftime("%Y-%m-%d")
BADGE_STAMP = NOW.strftime("%Y--%m--%d_UTC")

readme_path = ROOT / "README.md"
if readme_path.exists():
    txt = readme_path.read_text(encoding="utf-8")
    txt = re.sub(
        r"<!-- AUTO_UPDATE_START -->.*?<!-- AUTO_UPDATE_END -->",
        f"<!-- AUTO_UPDATE_START -->\nПоследнее обновление страницы: `{STAMP}`\n<!-- AUTO_UPDATE_END -->",
        txt,
        flags=re.DOTALL,
    )
    txt = re.sub(
        r"https://img\.shields\.io/badge/updated-[^-]+-38bdf8",
        f"https://img.shields.io/badge/updated-{BADGE_STAMP}-38bdf8",
        txt,
    )
    readme_path.write_text(txt, encoding="utf-8")

sitemap_path = ROOT / "docs" / "sitemap.xml"
if sitemap_path.exists():
    stxt = sitemap_path.read_text(encoding="utf-8")
    stxt = re.sub(r"<lastmod>[^<]+</lastmod>", f"<lastmod>{DATE_ONLY}</lastmod>", stxt)
    sitemap_path.write_text(stxt, encoding="utf-8")

print(f"Updated timestamps to {STAMP}")
