#!/usr/bin/env python3
"""Verify (or --fix) the CSP script hash and version consistency for v1.4.0."""
import base64, hashlib, pathlib, re, sys

VERSION = "1.4.0"
ROOT = pathlib.Path(__file__).resolve().parent.parent
APP = ROOT / f"speech_therapy_v{VERSION}.html"

def main() -> int:
    html = APP.read_text(encoding="utf-8")
    script = re.search(r"<script>(.*?)</script>", html, re.S).group(1)
    digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
    want = f"'sha256-{digest}'"
    errors = []
    if want not in html:
        if "--fix" in sys.argv:
            APP.write_text(re.sub(r"'sha256-[^']*'", lambda _: want, html, count=1), encoding="utf-8")
            print("CSP hash updated")
        else:
            errors.append("CSP hash is stale (run with --fix)")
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
