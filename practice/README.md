# practice — a GitHub sandbox 🏖️

This folder exists for one reason: to give you a **safe place to practice the GitHub
workflow** — branching, committing, pushing, opening pull requests, and merging — without
any risk to the real library in `src/`.

Nothing in here is imported by `darshini_viz`, and nothing here is covered by the tests.
You can change these files as many times as you like. Break them, revert them, redo them.
That's the point.

---

## The mental model (read this once)

Git and GitHub feel confusing until these five words click. Here they are, in order:

| Word | Plain-English meaning |
|---|---|
| **branch** | A private line of work. Your changes live here until they're ready, so `main` stays clean. |
| **commit** | A saved snapshot of your changes, with a message describing what you did. |
| **push** | Uploading your commits from your laptop to GitHub. |
| **pull request (PR)** | A proposal: "please pull my branch into `main`." It's where review and discussion happen. |
| **merge** | Accepting the proposal — your branch's changes become part of `main`. |

The whole loop is: **branch → change → commit → push → open PR → merge.** That's it.
Everything else is a variation on those six steps.

---

## The core loop, in *this* repo

You can do the entire loop right here, because you own this repo. Copy-paste along.

### 1. Start from an up-to-date `main`

```bash
git checkout main
git pull origin main
```

### 2. Make a branch for your change

Name it after what you're doing. One branch = one small idea.

```bash
git checkout -b practice/add-my-name
```

### 3. Make a small change

Pick something from [`TASKS.md`](TASKS.md). The easiest one: add a line to
[`guestbook.md`](guestbook.md).

### 4. Commit it

```bash
git add practice/guestbook.md
git commit -m "Add my name to the practice guestbook"
```

> Tip: `git status` before, and `git diff` before you stage, are your two best friends.
> They answer "what did I change?" and "what's about to be committed?"

### 5. Push the branch to GitHub

```bash
git push -u origin practice/add-my-name
```

The `-u` links your local branch to the one on GitHub, so next time a plain `git push`
is enough.

### 6. Open the pull request

Go to the repo on GitHub. You'll see a yellow banner: **"practice/add-my-name had recent
pushes — Compare & pull request."** Click it. Give the PR a title and a one-line
description, then **Create pull request**.

### 7. Merge it

Since it's your repo, you can merge your own PR. Click **Merge pull request → Confirm
merge**. Then delete the branch when GitHub offers to — tidy is good.

### 8. Clean up locally

```bash
git checkout main
git pull origin main            # bring the just-merged change down
git branch -d practice/add-my-name   # delete the local branch you're done with
```

🎉 That's one full loop. Do it again with a different task. After three or four passes,
the six steps stop feeling like a checklist and start feeling like breathing.

---

## What about *forking*?

Forking is the one piece you can't practice on your own repo, because you fork a repo you
**don't** own — it makes a copy under your account that you're allowed to push to. It's how
you contribute to other people's projects.

The classic, judgement-free place to practice it is the **first-contributions** project,
built specifically for this:

- Repo: <https://github.com/firstcontributions/first-contributions>
- Guide: <https://firstcontributions.github.io/>

The loop there is the same six steps as above, with two extra at the front:
**fork** (copy their repo to your account) and **clone** (download your fork to your laptop).
When you open the PR, you open it *from your fork into their repo*. They merge thousands of
these a week, so it's a real PR with zero pressure.

---

## A cheat sheet you'll actually reuse

```bash
git status                 # what's changed / what branch am I on?
git diff                   # show my unstaged changes
git checkout -b <name>     # make and switch to a new branch
git add <file>             # stage a file for the next commit
git commit -m "message"    # save a snapshot
git push -u origin <name>  # upload the branch (first time)
git checkout main          # switch back to main
git pull origin main       # get the latest main
git branch -d <name>       # delete a local branch you're done with
git log --oneline -5       # see the last 5 commits
```

If you get stuck or a command spooks you, `git status` almost always tells you where you
are and what to do next. When in doubt, run it.
