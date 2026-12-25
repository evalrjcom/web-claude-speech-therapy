#!/usr/bin/env python3
"""Verify (or --fix) the CSP script hashes and version consistency for v1.5.0."""
import base64, hashlib, pathlib, re, sys

VERSION = "1.5.0"
ROOT = pathlib.Path(__file__).resolve().parent.parent
APP = ROOT / f"speech_therapy_v{VERSION}.html"

def main() -> int:
    errors = []
    for page in (APP, ROOT / "index.html"):
        html = page.read_text(encoding="utf-8")
        script = re.search(r"<script>(.*?)</script>", html, re.S).group(1)
        digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
        want = f"'sha256-{digest}'"
        if want in html:
            continue
        if "--fix" in sys.argv:
            page.write_text(re.sub(r"'sha256-[^']*'", lambda _: want, html, count=1), encoding="utf-8")
            print(f"{page.name}: CSP hash updated")
        else:
            errors.append(f"{page.name}: CSP hash is stale (run with --fix)")
    names = [APP, ROOT / "index.html", ROOT / "README.md", ROOT / f"docs/USER_GUIDE_v{VERSION}.md",
             ROOT / f"docs/DEVELOPER_GUIDE_v{VERSION}.md", ROOT / f"docs/ROADMAP_v{VERSION}.md"]
    for path in names:
        found = set(re.findall(r"(?:\bv|_v)(\d+\.\d+\.\d+)", path.read_text(encoding="utf-8")))
        if found != {VERSION}:
            errors.append(f"{path.name}: versions found {sorted(found)}")
    print("\n".join(errors) or "OK")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
