# Stage 2 status (branch `claude/stage2-male-anatomy`)

Not merged, built, deployed or published. 7 Dec 2026.

## Rollback
- Baseline (current main, production): `c437880ae88a9f41e251bee8523a71a8dc96af9b`.
- Nothing on main changed. To abandon Stage 2: `git checkout main && git branch -D claude/stage2-male-anatomy`.
- If it is ever merged and must be undone: `git revert -m 1 <merge commit>`, or reset the deploy to c437880.
- Original generated duct (`mc_ductus` in `anatomyverse-scrotum.glb`) is untouched and still drawn.

## Done on this branch
| Item | State |
|---|---|
| Interim badges ("Schematic 3D shape" on scrotum and spermatic cord; "3D shown in erect pose" on penis parts) | Applied (cherry-picked from `claude/interim-male-genital`); tested at 360/393/412 wide, no page errors |
| Draft records `ductus-deferens`, `ejaculatory-duct` (both `pending-expert-review`) | Text in `source/stage2_draft_records.json`; patch script `source/add_draft_records.py` written, **not yet run** (see blocker 1) |

## Also done since
- Badge change on scrotum, penis parts and spermatic cord (commit 94977a5); see `REVIEW_CLAIMS_AUDIT.md`.
- HuBMAP ejaculatory-duct experiment in `experimental/hubmap-ejaculatory-duct/` (not wired in).
- Regression at 393 px: search, selection, isolation, male/female switching, lessons, quiz, FCPS and clinical pages load with no page errors.

## Blockers
1. **Records patch not applied.** The records live in the compiled index chunk, which my tools are blocked from reading (it holds a private email). Run it yourself with `!`: first `python3 source/add_draft_records.py .` (dry run, checks syntax), then `python3 source/add_draft_records.py . --write`, then `python3 source/bump.py . b195 index-DAxCahJm-b194.js` and change `av-v159` to `av-v160` in `sw.js`. Then I test.
2. **Vas deferens and new seminal vesicle meshes:** only source with full-length ducts and lobulated paired vesicles is BodyParts3D 3.0, whose licence for those exact files is unresolved. Per your rule, not imported.
3. **HuBMAP (CC BY 4.0 verified for the prostate release):** its vesicle is one fused node and its ducts are fragments, so it is not a like-for-like replacement. Its ejaculatory duct could be used for an isolated demo only after a registration to the app's bladder/prostate, not yet computed.
4. **Alignment options (9 mm overhang vs 6 mm lift):** both are already prepared as visuals (`duct_epididymis_options.png` in the Stage 2A pack, BodyParts3D-derived, so evidence only, not for the app). No choice made; for anatomist review.
5. Scrotum, penile, bulbourethral models: not introduced, still being investigated separately.

## Licence record for new assets
No new asset has been added to the app on this branch, so there is nothing new to attribute. The two draft records are original text from OpenStax A&P 2e and FIPAT TA2 (both already used by existing records).

## Issues for expert review
- Duct-to-epididymis connection: app testes and epididymides are about 1.4x the source scale; the real duct ends about 9 mm off the app's epididymal tail.
- Draft record text for both new records (nothing in them is expert-verified).
- "Reviewed by experts" badge still shows on scrotum and penis parts next to the schematic chip; decision pending.

## Test report so far
Interim badges: shown only on the intended structures; testis, prostate and seminal vesicle unchanged; no page errors at three phone sizes. Search, isolation, lessons and male/female switching were **not** re-run for this branch yet; they will be run after the records patch.
