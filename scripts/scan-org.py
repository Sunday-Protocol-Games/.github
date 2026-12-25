#!/usr/bin/env python3
"""Compare the organization's public repositories with profile/README.md.

    python3 scripts/scan-org.py               # check the README and each repository
    python3 scripts/scan-org.py --table-only  # facts for the members-only README

Needs the GitHub CLI (`gh`), signed in. Reads only; changes nothing. Every public repository must have a row in the
README, its license files, a README, a NOTICE, a description, a protected default branch,
secret scanning with push protection, and private vulnerability reporting. The license files are either LICENSE (code only) or
LICENSE.md and LICENSE-APACHE-2.0.txt (code beside material that is not licensed); the Apache text must be exact.
Exits 0 when all is well, 1 when something needs doing, and 2 when a GitHub call fails."""
import base64
import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

ORG = "Sunday-Protocol-Games"
README = Path(__file__).resolve().parent.parent / "profile" / "README.md"
# SHA-256 of https://www.apache.org/licenses/LICENSE-2.0.txt
APACHE = "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30"
NOT_LISTED = {".github", ".github-private"}


def gh(path, missing_ok=False):
    """Call gh api. With missing_ok, a 404 returns None. Any other failure is tried again, then stops the scan."""
    for attempt in range(3):
        r = subprocess.run(["gh", "api", path], capture_output=True, text=True)
        if r.returncode == 0:
            return json.loads(r.stdout) if r.stdout.strip() else {}
        if missing_ok and "(HTTP 404)" in r.stderr:
            return None
        time.sleep(2 ** attempt)
    print(f"gh api {path} failed:\n{r.stderr}", file=sys.stderr)
    sys.exit(2)


def every(kind):
    out, page = [], 1
    while batch := gh(f"orgs/{ORG}/repos?type={kind}&per_page=100&page={page}"):
        out += batch
        page += 1
    return sorted(out, key=lambda r: r["name"])


def lacks(r):
    """What a public repository still needs."""
    at, b = f"repos/{ORG}/{r['name']}", r["default_branch"]
    root = {f["name"] for f in gh(f"{at}/contents", missing_ok=True) or []}
    need = [f for f in ("NOTICE", "README.md") if f not in root]
    mixed = "LICENSE.md" in root
    text = "LICENSE-APACHE-2.0.txt" if mixed else "LICENSE"
    if text not in root:
        need.append(text)
    elif hashlib.sha256(base64.b64decode(gh(f"{at}/contents/{text}")["content"])).hexdigest() != APACHE:
        need.append(f"the exact Apache 2.0 text in {text}")
    if mixed and "LICENSE" in root:
        need.append("a choice between LICENSE and LICENSE.md (it has both)")
    if not r["description"]:
        need.append("a description")
    if gh(f"{at}/branches/{b}/protection", missing_ok=True) is None and not gh(f"{at}/rules/branches/{b}", missing_ok=True):
        need.append(f"protection for {b}")
    s = gh(at).get("security_and_analysis") or {}
    for key in ("secret_scanning", "secret_scanning_push_protection"):
        if s.get(key, {}).get("status") != "enabled":
            need.append(key.replace("_", " "))
    if not (gh(f"{at}/private-vulnerability-reporting", missing_ok=True) or {}).get("enabled"):
        need.append("private vulnerability reporting")
    return need


def main():
    public = [r for r in every("public") if r["name"] not in NOT_LISTED]
    if "--table-only" in sys.argv[1:]:
        for kind, repos in (("Public", public), ("Private", [r for r in every("private") if r["name"] not in NOT_LISTED])):
            print(f"{kind} repositories: {len(repos)}")
            for r in repos:
                print(f"  {r['name']}: {r['description'] or '(no description)'}, last pushed {r['pushed_at'][:10]}{', archived' if r['archived'] else ''}")
        return
    listed = set(re.findall(r"^\| \[[^\]]+\]\(https://github\.com/" + ORG + r"/([^)/]+)\) \|", README.read_text(encoding="utf-8"), re.M))
    problems = []
    for r in public:
        name = r["name"]
        if r["archived"]:
            if name in listed:
                problems.append(f"{name} is archived but still in the README")
            continue
        if name not in listed:
            problems.append(f"{name} is not in the README. Its description: {r['description'] or '(none)'}")
        if need := lacks(r):
            problems.append(f"{name} lacks {', '.join(need)}")
    problems += [f"{n} is in the README but is not a public repository" for n in sorted(listed - {r["name"] for r in public})]
    print(f"{len(public)} public repositories; {len(listed)} in the README")
    for p in problems:
        print(f"  - {p}")
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
