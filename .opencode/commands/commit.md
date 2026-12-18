---
description: Review the diff, stage and commit signed changes, suggesting a message when $ARGUMENTS is empty, then pull --rebase from origin main
---

Review the current diff (`git status` and `git diff`, including untracked files). Stage the project changes with `git add`. If "$ARGUMENTS" is empty, suggest a commit message based on the diff and ask the user to confirm or edit it in a prompt box using the question tool. Commit using the resulting message (or "$ARGUMENTS" when provided). The commit must be signed: use `git commit -S`. Leave unrelated or generated files out of the commit. After the commit succeeds, run `git pull --rebase origin main` and report the result.
