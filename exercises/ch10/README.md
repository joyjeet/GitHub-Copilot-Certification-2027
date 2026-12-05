# Chapter 10 exercise: review a pull request with Copilot on GitHub.com

Trailhead Gear Rentals is fictional. Copilot's review comments vary from run to run, so your review will not
match the video. The test is the fixed reference; the review is a helper.

## The task
`exercises/ch10/loyalty.py` is a change that is waiting for review. It was written for this course with
**five deliberate defects**. Find them with Copilot code review, your own reading and the test.

You need your own copy of this repository on GitHub.com and a Copilot plan that includes code review on
GitHub.com. Without that, do steps 5 to 7 only: they need no account.

## Steps
1. Create a branch, change one line of `exercises/ch10/loyalty.py` (for example the module docstring) so that the
   file is part of the diff, push the branch and open a pull request. Leave the description empty.
2. In the description field, open the Copilot actions menu and choose **Summary**. Read the generated summary and
   correct anything that is wrong before you save it.
3. Under **Reviewers**, next to **Copilot**, select **Request**. Wait for the review.
4. Read every comment. For each one decide: correct and useful, correct but minor, or wrong. Write your decision in
   a reply or in your notes.
5. Run the check from the repository root. It fails on purpose before you fix the file:

```bash
python -m pytest -q solutions/ch10 --impl exercises/ch10
```

6. Compare three lists: what Copilot reported, what the failing tests show, and `solutions/ch10/REVIEW_NOTES.md`.
7. Fix the file (apply a suggested change only when you understand it), push, and run the check again.

## Constraints
- Do not merge only because the review has no more comments. The test and your own reading decide.
- Do not paste real credentials anywhere. The key-like constant in the starter is a harmless placeholder.

## Done when
- The check reports `7 passed` for your fixed file.
- You can name one defect Copilot found, and say whether it missed any of the five.
- You can explain why a Copilot review does not replace a human approval by default.
