---
description: Review the diff, stage and commit signed changes with $ARGUMENTS as the message, then pull --rebase from origin main
---

Review the current diff (`git status` and `git diff`, including untracked files). Stage the project changes with `git add`, then commit them using "$ARGUMENTS" as the commit message. The commit must be signed: use `git commit -S`. Leave unrelated or generated files out of the commit. After the commit succeeds, run `git pull --rebase origin main` and report the result.
