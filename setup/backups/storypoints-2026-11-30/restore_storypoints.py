"""Undo the Nov 30 story-points change to GitHub issues.

    python setup/backups/storypoints-2026-11-30/restore_storypoints.py            # dry run
    python setup/backups/storypoints-2026-11-30/restore_storypoints.py --apply    # restore (needs gh)

Puts every issue's title, body, labels, assignees, milestone and open/closed state back to the
snapshot taken just before the change (issues-2026-11-30.json), closes the issues the change
created (storypoints-applied.json), and reopens PR #42 if the change closed it.
Nothing is deleted. The README table is a pull request: undo it by closing or reverting that PR.
"""
import json
import subprocess
import sys
from pathlib import Path

REPO = "GaelA893/IDS-Project"
HERE = Path(__file__).resolve().parent
APPLY = "--apply" in sys.argv

issues = json.loads((HERE / "issues-2026-11-30.json").read_text(encoding="utf-8"))
pr42 = json.loads((HERE / "pr42-2026-11-30.json").read_text(encoding="utf-8"))
applied_file = HERE / "storypoints-applied.json"
applied = json.loads(applied_file.read_text(encoding="utf-8")) if applied_file.exists() else {}


def gh(method, path, payload):
    print(f"{'APPLY' if APPLY else 'dry-run'}: {method} {path} {sorted(payload)}")
    if APPLY:
        subprocess.run(["gh", "api", "-X", method, f"repos/{REPO}/{path}", "--input", "-"],
                       input=json.dumps(payload), text=True, check=True, stdout=subprocess.DEVNULL)


touched = set(applied.get("edited_issues", [i["number"] for i in issues]))
for i in issues:
    if i["number"] not in touched:
        continue
    payload = {"title": i["title"], "body": i["body"] or "", "state": i["state"],
               "milestone": i["milestone"], "labels": i["labels"], "assignees": i["assignees"]}
    if i["state"] == "closed" and i.get("state_reason"):
        payload["state_reason"] = i["state_reason"]
    gh("PATCH", f"issues/{i['number']}", payload)

for n in applied.get("created_issues", []):
    gh("POST", f"issues/{n}/comments", {"body": "Reverted: the Nov 30 story-points change was rolled back."})
    gh("PATCH", f"issues/{n}", {"state": "closed", "state_reason": "not_planned"})

if pr42.get("state") == "open" and applied.get("closed_pr42"):
    gh("PATCH", "pulls/42", {"state": "open"})

print("\nDone." if APPLY else "\nDry run only. Re-run with --apply to restore.")
