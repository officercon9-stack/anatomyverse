# Records patch: review pack (nothing applied to the branch)

Script: `source/add_draft_records.py` (complete file sent with this document). Records file: `source/stage2_draft_records.json`.
Target: the structure records in `assets/assetManifest-D3o27EUe-b190.js` (not the index chunk). It inserts the two records right after `seminal-vesicle`.

## Confirmation: nothing existing is overwritten
The script refuses to run unless every check passes (all passed in a dry run on 7 Dec 2026):
- both records are `pending-expert-review`;
- the insertion point occurs exactly once;
- neither new id appears in the records chunk (ids, objectMap, overlays, text) and no other chunk defines a record with that id (the structure sheet chunk now mentions `ejaculatory-duct` only for the left/right chip);
- **pure insertion**: every original byte before and after the inserted text is identical;
- record ids go from 1,529 to 1,531 in that chunk; the only new ids are the two;
- the number of objectMap blocks is unchanged; the patched file passes a JavaScript syntax check.

## Tested in the running app (on a throwaway copy, not the branch)
- Records at runtime: 1,763 before, 1,765 after. Added: `ductus-deferens`, `ejaculatory-duct`.
- All 1,763 existing records compared field by field: 0 changed, 0 missing.
- Search for "ejaculatory" finds the new record. Both open in the structure sheet with "Expert review pending" and "No 3D object in current model" (they have no mesh).
- Male/female switching works; no page errors before or after.

## Before and after (affected data)
| | Before | After |
|---|---|---|
| Records | 1,763 | 1,765 |
| Order around the insert | seminal-vesicle, penis | seminal-vesicle, **ductus-deferens, ejaculatory-duct**, penis |
| objectMap, overlays, assets, other records | unchanged | unchanged |
| New records' status | n/a | `pending-expert-review` (both) |

## The two records exactly as they will be added
### Ductus (vas) deferens (`ductus-deferens`)

- **id:** ductus-deferens
- **name:** Ductus (vas) deferens
- **latinName:** Ductus deferens
- **synonyms:** vas deferens; deferent duct; seminal duct
- **sex:** male
- **system:** reproductive
- **region:** pelvis
- **layer:** organs
- **location:** From the tail of the epididymis, up in the spermatic cord through the inguinal canal, then into the pelvis, behind the bladder, to join the duct of the seminal vesicle.
- **description:** A muscular tube about 45 cm long. Its end near the seminal vesicle widens into the ampulla.
- **function:** Carries sperm from the epididymis towards the urethra, driven by contraction of its thick muscular wall during emission.
- **bloodSupply:** Artery to the ductus deferens, usually from the inferior vesical or umbilical artery, with anastomoses with the testicular artery.
- **venousDrainage:** Pampiniform plexus and the vesical venous plexus.
- **innervation:** Sympathetic fibres from the inferior hypogastric (pelvic) plexus.
- **clinicalRelevance:** Cut or tied in vasectomy. Absent in congenital bilateral absence of the vas deferens, which is linked to cystic fibrosis gene variants. It can be felt in the upper scrotum as a firm cord.
- **landmarks:** Tail of epididymis; Deep inguinal ring; Ampulla; Ureter (crossed above it)
- **learningObjectives:** Trace the ductus from the epididymis to the ejaculatory duct.; Name its parts.; Explain vasectomy.
- **sources:** fipat-ta2 (Ductus deferens); openstax-ap2e (Chapter 27: The Reproductive System)
- **reviewStatus:** pending-expert-review

### Ejaculatory duct (`ejaculatory-duct`)

- **id:** ejaculatory-duct
- **name:** Ejaculatory duct
- **latinName:** Ductus ejaculatorius
- **synonyms:** ejaculatory ducts
- **sex:** male
- **system:** reproductive
- **region:** pelvis
- **layer:** organs
- **location:** Formed behind the bladder neck by the union of the ductus deferens and the duct of the seminal vesicle; runs forward through the prostate to open into the prostatic urethra beside the prostatic utricle.
- **description:** A short duct about 2 cm long; one on each side.
- **function:** Carries sperm and seminal fluid into the prostatic urethra during ejaculation.
- **bloodSupply:** Branches of the inferior vesical and middle rectal arteries, with the artery to the ductus deferens.
- **venousDrainage:** Prostatic venous plexus.
- **innervation:** Inferior hypogastric (pelvic) plexus.
- **clinicalRelevance:** Obstruction, or a cyst of the ejaculatory duct, can cause obstructive azoospermia and low semen volume; it is looked for by transrectal ultrasound.
- **landmarks:** Seminal colliculus; Prostatic utricle; Prostatic urethra
- **learningObjectives:** Name the two structures that join to form it.; Describe where it opens.
- **sources:** fipat-ta2 (Ductus ejaculatorius); openstax-ap2e (Chapter 27: The Reproductive System)
- **reviewStatus:** pending-expert-review

Text is written from standard anatomy and cited to FIPAT TA2 and OpenStax A&P 2e. Nothing in it is expert-verified.

## To apply later (after your approval)
`python3 source/add_draft_records.py . --write`, then `python3 source/bump.py . b197 assetManifest-D3o27EUe-b190.js` and change `av-v161` to `av-v162` in `sw.js`. I can run this myself; no action needed from you.
