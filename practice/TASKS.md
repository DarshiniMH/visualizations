# Practice tasks 📋

A menu of tiny, self-contained changes to run through the branch → PR → merge loop with.
They're graded from "never touched git" to "starting to feel comfortable." Each one is
meant to be **one branch and one pull request**.

Do them in any order. Repeat them freely — the goal is reps, not finishing a list.

---

## 🟢 Level 1 — one line, one PR

**1. Sign the guestbook.**
Add a line with your name and today's date to [`guestbook.md`](guestbook.md).
- Branch idea: `practice/sign-guestbook`
- This is the smallest possible real change. Do it first.

**2. Fix the typo.**
There's a deliberate typo in [`playground.py`](playground.py) — the word `recieve` in a
comment (it should be `receive`). Find it, fix it, PR it.
- Branch idea: `practice/fix-typo`

---

## 🟡 Level 2 — a small, meaningful edit

**3. Add your favourite colour to the wishlist.**
Open [`playground.py`](playground.py) and add one entry to the `WISHLIST` list — a colour
name you'd like the library to have one day. Keep the style of the existing entries.
- Branch idea: `practice/wishlist-color`

**4. Change what the playground prints.**
The `main()` function in `playground.py` prints a friendly message. Reword it to something
you like better, then run `python practice/playground.py` to confirm it still works before
you commit.
- Branch idea: `practice/reword-greeting`

---

## 🟠 Level 3 — practise the collaborative bits

**5. Open a PR, then push a *second* commit to it.**
Make any Level 1 change and open the PR. **Before merging**, notice a "mistake," make
another small edit on the *same branch*, commit, and `git push`. Watch the PR update itself
automatically. This is the single most important thing to internalise: **a PR tracks a
branch, not a single commit.** New pushes to the branch appear in the open PR.

**6. Review your own PR before merging.**
On the PR page, open the **Files changed** tab. Read your own diff as if someone else wrote
it. Leave a comment on a line. Then merge. This is exactly what reviewing someone else's
contribution feels like.

**7. Deliberately create — and resolve — a merge conflict.**
Advanced, and genuinely useful:
1. On `main`, note a line in `guestbook.md`.
2. Make branch `practice/conflict-a`, edit that line, commit, push, open a PR, **merge it**.
3. Make branch `practice/conflict-b` *from the old `main`* (before step 2), edit the **same
   line** differently, commit, push, open a PR.
4. GitHub will say the branch has conflicts. Follow its prompts (or `git pull origin main`
   into your branch) to resolve them. Fixing a conflict once removes most of the fear of them.

---

## How to know you've "got it"

You've internalised the workflow when you can, without looking anything up:

- [ ] Start a branch, make a change, and open a PR in under two minutes.
- [ ] Explain the difference between **commit**, **push**, and **merge** to someone else.
- [ ] Push a follow-up commit to an already-open PR without panicking.
- [ ] Resolve a merge conflict without closing the laptop.

When those feel routine, you're ready to send a real PR to a real project. The
first-contributions link in [`README.md`](README.md) is a gentle first target.
