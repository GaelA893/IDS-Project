"""Add user stories and story points to every planned issue, and create the four remaining stories.

    python apply_storypoints.py            # dry run
    python apply_storypoints.py --apply    # do it

Undo: restore_storypoints.py (uses the snapshot taken before this ran).
"""
import json
import subprocess
import sys
from pathlib import Path

REPO = "GaelA893/IDS-Project"
APPLY = "--apply" in sys.argv
HERE = Path(__file__).resolve().parent
GAEL, L1P, MEG = "GaelA893", "L1PsterGram", "megifrausto-design"
PHASE2 = 2
NOTE = "sized Nov 30, 2026; for finished stories this was after the work (see the README contribution table)"

# issue -> (user story, points, per-member?)
STORIES = {
    2:  ("As a team member, I want a working local setup and a first reviewed commit, so that I can contribute from day one.", 1, True),
    3:  ("As the team, we want all three laptops confirmed on the same environment, so that our results are comparable.", 1, False),
    4:  ("As the team, we want the three attack datasets downloaded, checked against Table III and shared, so that everyone can run their experiments.", 3, False),
    5:  ("As the team, we want the authors' KitNET running on our machines, so that we know the pipeline works before the full runs.", 2, False),
    6:  ("As a reviewer, I want the paper's target numbers read independently from Fig. 9, so that we compare against the right values.", 2, False),
    7:  ("As a reader, I want a wiki and an underspecification register, so that every gap in the paper and how we resolved it is documented.", 3, False),
    11: ("As a reader, I want a verified metric implementation and one paper-vs-ours table, so that the gap is quantified.", 3, False),
    12: ("As a reviewer, I want the training split justified from the data, so that our results can't be dismissed as trained on attack traffic.", 5, False),
    14: ("As a reader, I want to know how much the paper's unstated settings move the results, and on what machines they were produced, so that the gap can be explained and repeated.", 5, False),
    16: ("As a reader, I want a reasoned explanation of where and why our results diverge from the paper, so that the reproduction's conclusion is clear.", 5, False),
    17: ("As the team, we want a slide deck in which each member presents their own work, so that we present a clear reproduction on time.", 2, True),
    30: ("As a reader, I want the Mirai experiments run, plotted and written up, so that the paper's Mirai claim is tested.", 5, False),
    31: ("As a reader, I want the SYN DoS experiments run, plotted and written up, so that the paper's SYN DoS claim is tested.", 5, False),
    32: ("As a reader, I want the ARP MitM experiments run, plotted and written up, so that the paper's ARP MitM claim is tested.", 5, False),
    33: ("As a reader, I want an introduction and a method section, so that I understand the claim and can repeat our work.", 5, False),
    41: ("As the instructor, I want each member's story points and AI use recorded at the bottom of the README, so that contribution can be graded.", 1, True),
}

NEW = [
    dict(key="wiki", title="[P2] Put the reproduction report into the GitHub wiki", assignees=[L1P], labels=["team", "docs", "sp:3"],
         story=("As the instructor, I want the reproduction report in the GitHub wiki, so that I can read the claim, method, results and discussion in one place.", 3),
         body="""### Why
The rubric grades the **GitHub Wiki Reproduction Report** (5% of the course grade): claim and result in a table, method and deviations, explanation of the gap, and a clean sidebar. Our report is written in `report/` in the repo; the wiki's Results page is still an empty template.

### Steps (browser only)
1. Wait until the report sections are merged into `main` (#33 intro/method, #11 comparison, #16 discussion, plus the three `report/results-*.md`).
2. On the wiki, edit or create these pages, pasting the **raw Markdown** of each file (open the file on GitHub, click **Raw**, Ctrl+A, Ctrl+C):
   | Wiki page | Paste from |
   |---|---|
   | Paper-and-Claim (check it) | `report/intro.md` (claim paragraph) |
   | Method | `report/method.md` |
   | Results | `report/comparison.md`, then the three `report/results-*.md` |
   | Sensitivity | `report/sensitivity.md` |
   | Discussion | `report/discussion.md` |
3. Images: in the wiki, change `../figures/NAME.png` to `https://github.com/GaelA893/IDS-Project/blob/main/figures/NAME.png?raw=true`.
4. Update `_Sidebar` so every page above is listed, and update **Home** (it still shows the old Dec 10 timeline and A/B/C roles).
5. Click every sidebar link once to check it works.

### Done when
- Results, Method, Sensitivity and Discussion pages exist and match the repo files; all figures show.
- Sidebar and Home are current; no broken links.
- Comment here: `Done. Actual time: <x> h`."""),
    dict(key="demo", title="[P2] Live reproduction demo for the presentation", assignees=[L1P], labels=["team", "experiment", "sp:2"],
         story=("As the audience, we want to see the pipeline reproduce one number live from a clean checkout, so that the result is credible.", 2),
         body="""### Why
"Live reproduction" is **40%** of the presentation score: the repository runs from a clean checkout in front of the room and reproduces at least one number from the comparison table. On your laptop the full Mirai m = 10 run takes about **2½ minutes** (the sensitivity baseline in #40 took ~145 s).

### Rehearse tonight
1. In a new folder: `git clone https://github.com/GaelA893/IDS-Project.git demo` then `cd demo`.
2. Set up: `python -m venv .venv`, activate it, `pip install -r requirements.txt`, `git clone --depth 1 https://github.com/ymirsky/Kitsune-py external/Kitsune-py`.
3. Copy only the Mirai files into `demo/data/raw/Mirai/`.
4. Run: `python src/run_kitnet.py --attack Mirai --train-packets 55000 --fm-grace 5000 --ad-grace 50000 --group demo`
5. It should print **AUC 0.94786** and **EER 0.09686**, the Mirai m = 10 row of the comparison table.

### On the day
- Do steps 1 to 3 before the presentation (setup and data copy are not the point); start step 4 when the demo slide comes up, talk through the pipeline while it runs, then show the printed numbers next to the table.
- Backup: a screenshot of tonight's successful run in case the projector laptop fails.

### Done when
- A rehearsal run printed AUC 0.94786 / EER 0.09686 (paste the output as a comment here, with `Actual time: <x> h`)."""),
    dict(key="board", title="[P2] Set up the GitHub Project board", assignees=[GAEL], labels=["team"],
         story=None,
         body="""### Why
The Project board is 8% of the course grade, and the repo has no board yet. Claude can't create one from its session; it needs your GitHub login.

### Steps (Git Bash, in the project folder, ~10 min)
1. Wait until the README contribution-table pull request (it adds `setup/create_board.sh`) is merged, then `git checkout main` and `git pull`.
2. `gh auth refresh -s project` (approve in the browser).
3. `bash setup/create_board.sh`
   It creates the board "Kitsune Reproduction", adds every open and completed issue, and fills a **Story points** field from each issue's `sp:N` label. It changes nothing else.
   (Don't re-run `setup/bootstrap_github.sh`: it predates the plan changes and would recreate old milestones and issues.)
4. On the board: **⋯ → Settings → New field → Iteration** (1-week iterations), then set each card to the week it was worked on.

### Done when
- The board link works and every story (open and closed) is on it with assignee, milestone, story points and iteration."""),
    dict(key="logistics", title="[P2] Record weekly working hours and the commit-approach vote", assignees=[GAEL], labels=["team", "docs"],
         story=None,
         body="""### Why
The proposal criterion "Team and logistics" asks for agreed weekly working hours and a recorded unanimous commit-approach vote. Neither is written down anywhere.

### Steps
1. In the team chat, agree on (a) the hours you actually worked together each week and (b) the commit approach you've been using (one branch + one pull request per issue, reviewed by a teammate).
2. Add a dated entry to the wiki page **Meeting-Notes** (dated today, Nov 30): the agreed hours, the commit approach, and each member's vote ("Gael: yes, L1PsterGram: yes, meggy: yes").
3. Comment here with a link to the entry.

### Done when
- The Meeting-Notes entry exists with all three votes."""),
]


def api(method, path, payload=None):
    print(f"{'APPLY' if APPLY else 'dry-run'}: {method} {path}" + (f"  {payload.get('title', '')}" if isinstance(payload, dict) else ""))
    if not APPLY:
        return {"number": 0}
    r = subprocess.run(["gh", "api", "-X", method, f"repos/{REPO}/{path}", "--input", "-"],
                       input=json.dumps(payload or {}), text=True, capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"FAILED {method} {path}: {r.stderr.strip()[:300]}")
    return json.loads(r.stdout) if r.stdout.strip() else {}


def header(story, points, per_member):
    pts = f"{points} per member" if per_member else str(points)
    return f"> **User story:** {story}\n> **Story points:** {pts} ({NOTE})\n\n"


def main():
    for p in (1, 2, 3, 5):  # labels
        if APPLY:
            subprocess.run(["gh", "api", "-X", "POST", f"repos/{REPO}/labels", "-f", f"name=sp:{p}",
                            "-f", "color=ededed", "-f", f"description={p} story point(s)"], capture_output=True)
    current = {i["number"]: i for i in json.loads((HERE / "issues-2026-11-30.json").read_text(encoding="utf-8"))}
    edited = []
    for n, (story, pts, per_member) in STORIES.items():
        i = current[n]
        body = i["body"] or ""
        if body.startswith("> **User story:**"):
            print(f"skip #{n}: already has a story"); continue
        labels = sorted(set(i["labels"]) | {f"sp:{pts}"})
        api("PATCH", f"issues/{n}", {"body": header(story, pts, per_member) + body, "labels": labels})
        edited.append(n)
    created = {}
    for spec in NEW:
        body = (header(*spec["story"], False) if spec["story"] else "") + spec["body"]
        r = api("POST", "issues", {"title": spec["title"], "body": body, "labels": spec["labels"],
                                   "assignees": spec["assignees"], "milestone": PHASE2})
        created[spec["key"]] = r.get("number")
    if APPLY:
        (HERE / "storypoints-applied.json").write_text(json.dumps(
            {"edited_issues": edited, "created_issues": list(created.values()), "by_key": created}, indent=2))
    print("created:", created)


if __name__ == "__main__":
    main()
