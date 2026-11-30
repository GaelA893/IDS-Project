#!/usr/bin/env bash
# Create the "Kitsune Reproduction" Project board, add every real issue (open and completed;
# closed "not planned" ones are skipped) and fill a "Story points" field from the sp:N labels.
# Only touches the board: no labels, milestones or issues are created or changed.
#
# Run in Git Bash from the repo folder (needs the GitHub CLI):
#   gh auth refresh -s project      # once, approve in the browser
#   bash setup/create_board.sh
#
# Safe to re-run: reuses the board if it exists; adding an item twice is a no-op.
# To undo: delete the board on GitHub (board → ⋯ → Settings → Delete project). Issues are not affected.
set -euo pipefail
OWNER="GaelA893"; REPO="GaelA893/IDS-Project"; TITLE="Kitsune Reproduction"

NUM="$(gh project list --owner "$OWNER" --format json --jq ".projects[] | select(.title==\"$TITLE\") | .number" | head -1)"
if [ -z "$NUM" ]; then
  NUM="$(gh project create --owner "$OWNER" --title "$TITLE" --format json --jq '.number')"
  echo "Created board #$NUM"
else
  echo "Using existing board #$NUM"
fi
gh project link "$NUM" --owner "$OWNER" --repo "$REPO" >/dev/null 2>&1 || true
PROJECT_ID="$(gh project view "$NUM" --owner "$OWNER" --format json --jq '.id')"

FIELD_ID="$(gh project field-list "$NUM" --owner "$OWNER" --format json --jq '.fields[] | select(.name=="Story points") | .id' | head -1)"
if [ -z "$FIELD_ID" ]; then
  FIELD_ID="$(gh project field-create "$NUM" --owner "$OWNER" --name "Story points" --data-type NUMBER --format json --jq '.id')"
  echo "Added 'Story points' field"
fi

gh issue list --repo "$REPO" --state all --limit 200 --json url,number,stateReason,labels \
  --jq '.[] | select(.stateReason != "NOT_PLANNED") | "\(.url) \(.number) \([.labels[].name | select(startswith("sp:")) | ltrimstr("sp:")] | first // "")"' |
while read -r url number points; do
  ITEM_ID="$(gh project item-add "$NUM" --owner "$OWNER" --url "$url" --format json --jq '.id')"
  if [ -n "$points" ]; then
    gh project item-edit --id "$ITEM_ID" --project-id "$PROJECT_ID" --field-id "$FIELD_ID" --number "$points" >/dev/null
  fi
  echo "  #$number on the board${points:+ ($points pts)}"
done

echo
echo "Board: https://github.com/users/$OWNER/projects/$NUM"
echo "Last step by hand: board → ⋯ → Settings → New field → Iteration (1 week), then set each card's iteration."
