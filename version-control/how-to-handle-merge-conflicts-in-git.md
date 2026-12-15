---
title: "How to handle merge conflicts in Git?"
id: 50
category: "Version Control"
difficulty: "Beginner"
tags:
  - devops
  - version-control
  - interview-questions
---

# How to handle merge conflicts in Git?

**Short answer:** Fetch the latest target branch, merge or rebase, inspect each conflicted file, resolve by choosing or combining the changes, remove the markers, run the tests, then `git add` and complete the merge or `git rebase --continue`.

## Detail

A conflict occurs when two branches change the same lines, or when one deletes a file the other modified. Git marks the region and stops.

**The workflow**

```bash
git fetch origin
git rebase origin/main          # or: git merge origin/main

git status                      # lists "both modified" files
git diff --name-only --diff-filter=U

# edit each file, or use a merge tool
git mergetool

git add path/to/resolved.js
git rebase --continue           # or: git commit   (for a merge)
```

**Reading the markers**

```text
<<<<<<< HEAD
const timeout = 30;          # the branch you are on (during merge)
=======
const timeout = 60;          # the incoming change
>>>>>>> feature/timeouts
```

Note that during a _rebase_ the sides are inverted relative to a merge - `HEAD` is the upstream branch. This trips people up constantly.

**Useful tools**

- `git checkout --ours <file>` / `--theirs <file>` when one side wins wholesale.
- `git merge --abort` / `git rebase --abort` to get back to safety.
- `git config rerere.enabled true` - Git remembers how you resolved a conflict and replays it, which is a large win during long rebases.
- `git log --merge -p <file>` to see the commits from both sides that touched the file.
- `git config --global merge.conflictStyle zdiff3` (Git 2.35+) adds the **common ancestor** to the markers, so you can see what each side changed rather than guessing - the single most useful setting for resolving conflicts correctly.

**Prevention beats cure:** short-lived branches, frequent integration, small pull requests, agreed code formatting (so whitespace never conflicts), and avoiding wide refactors during a busy period.

The limitation to state: Git only detects **textual** conflicts. Two changes to different lines can merge cleanly and still break the program (one branch renames a function, the other adds a call to the old name), which is why tests after every resolution - and a merge queue that tests the combined result - matter more than the resolution itself.

## Example

```bash
git config --global merge.conflictStyle zdiff3
git merge feature/timeouts
# CONFLICT (content): Merge conflict in src/config.js

cat src/config.js
# <<<<<<< HEAD
# const timeout = 30;
# ||||||| base
# const timeout = 10;
# =======
# const timeout = 60;
# >>>>>>> feature/timeouts
#   -> both sides changed 10; decide deliberately (here: keep 60)

git checkout --theirs src/config.js      # or edit by hand
git add src/config.js
npm test                                 # a clean merge can still be wrong
git commit --no-edit                     # completes the merge

# During a rebase, --ours/--theirs are swapped: --ours is the upstream you are replaying onto
```

## Interview tips

- Always mention running the tests after resolving - a syntactically clean resolution can still be semantically wrong.
- `rerere` is a detail that signals real day-to-day Git experience.
- Frame prevention as the primary answer; conflict resolution is a symptom of long-lived branches.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is Continuous Integration?]] (`#3`): [What is Continuous Integration?](../core-devops-concepts/what-is-continuous-integration.md)
- [[How does the Kubernetes API server handle optimistic concurrency control using resourceVersion?]] (`#624`): [How does the Kubernetes API server handle optimistic concurrency control using resourceVersion?](../container-orchestration-advanced/how-does-the-kubernetes-api-server-handle-optimistic-concurrency-control-using-resourceversion.md)
- [[What is the difference between trunk-based development and GitFlow in modern continuous delivery?]] (`#537`): [What is the difference between trunk-based development and GitFlow in modern continuous delivery?](../cicd/what-is-the-difference-between-trunk-based-development-and-gitflow-in-modern-continuous-delivery.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Version Control](./README.md) · [All topics](../README.md)
