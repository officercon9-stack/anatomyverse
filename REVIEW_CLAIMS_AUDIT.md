# Audit of "reviewed by experts" claims (branch claude/stage2-male-anatomy, 7 Dec 2026)

## Evidence that exists
- One written statement (AUDIT_REPORT.md, 4 Nov 2026): the owner said all structure records, questions and lessons were reviewed by two named doctors (MBBS). The tooling did not observe the review. Earlier, on 27 Oct, status was set to `reviewed` at the owner's instruction.
- The review pack (`store/review/AnatomyVerse_expert_review_pack.xlsx`) lists 444 structures and 42 questions. Every Decision cell is blank and the Sign-off sheet is empty.
- No itemised, per-structure sign-off exists anywhere in the repo. The statement covers about 1,500 records; the app now has 1,763, and the history before 18 Nov is not in git, so records added after 4 Nov cannot be identified from the repo.

## What the app currently claims (read from the running app)
| Where | Claim | Backing |
|---|---|---|
| Structure sheet badge | "Reviewed by experts" on 1,758 of 1,763 records | Owner's blanket statement only |
| Home page | "Content ... is reviewed by experts" | Same |
| Quiz page | "Questions with the reviewed badge were reviewed by experts"; emergency and FCPS questions "awaiting clinician review" | Same, and the page already separates unreviewed questions honestly |
| Lessons, Clinical pages | "Reviewed by experts" badge; Clinical emergency item "Awaiting clinician review" | Same |
| FCPS page | "not been reviewed by a clinician" | Accurate |
| 5 records | no badge: `renal-medulla` x3 pending; `cauda-equina`, `spinal-nerve-roots` have no status | Accurate (no claim) |

## Changed on this branch
Scrotum, spermatic cord, penis, corpora cavernosa, corpus spongiosum and glans penis now show "Text pending expert review" instead of "Reviewed by experts", plus the schematic or erect-pose chip. Done in the Lab chunk only; record data is unchanged. Tested at 360, 393 and 412 px wide.

## Not changed, needs your decision
The other 1,752 badges, the Home text and the Quiz and Lessons wording rest on the owner's statement alone. I left them because you said to keep claims where evidence exists, and a written statement is the only evidence there is. Options:
1. Keep them, as the owner attests the review (current state).
2. Keep them only for records in the review pack that a reviewer actually signs, and show "Text pending expert review" elsewhere. This is the strictest and needs the pack filled in.
3. Change the blanket wording to "Reviewed by the app's clinical team" with the date.
The two draft records will show "pending expert review" automatically once added.


## Update (7 Dec 2026, 12:00)
On the owner's explicit instruction the "Reviewed by experts" wording was restored on all structure sheets, Home, Quiz, Tutor and the Legal page (with the dated 4 Nov statement). The two new draft records stay `pending-expert-review`, as previously instructed. The evidence position is unchanged: no per-record sign-off is on file.
