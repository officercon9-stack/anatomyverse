# Migration proposal: separate right/left ovary and uterine-tube records

Status: **prepared and tested on a scratch copy. NOT applied to the branch.** Applying it needs your go-ahead.
Branch: `claude/stage4-female-anatomy`. Nothing is merged, deployed or uploaded.

## 1. What is already separate, and what is not

| Structure | Today | After migration |
|---|---|---|
| Uterus | Own record `uterus` (meshes `hm_uterus_*`) | No change needed |
| Cervix | Own record `cervix` | No change |
| Fimbriae | Own record `fimbriae-of-uterine-tube` (both sides in one record) | No change |
| Ovary, right and left | One record `ovary`; both meshes map to it | New `ovary-right`, `ovary-left` |
| Uterine tube, right and left | One record `uterine-tube`; 6 meshes map to it | New `uterine-tube-right`, `uterine-tube-left` |

## 2. Current records (kept byte-for-byte)

- `ovary` "Ovary", `reviewStatus: reviewed`, synonyms `ovaries`, location "Lateral pelvic wall, on either side of the uterus."
- `uterine-tube` "Uterine tube", `reviewStatus: reviewed`, `parentId: uterus`, synonyms `fallopian tube`, `oviduct`.
- `uterus`, `cervix`, `fimbriae-of-uterine-tube`: unchanged.

## 3. Proposed new records (four, all `pending-expert-review`)

Full text is in `source/repro_split_records.json`. Each is the existing reviewed parent text narrowed to one side. It adds no new anatomy.

| id | Name | side | parentId | What is side-specific |
|---|---|---|---|---|
| `ovary-right` | Right ovary | right | `ovary` | Right ovarian vein drains directly to the IVC; appendicitis mimic |
| `ovary-left` | Left ovary | left | `ovary` | Left ovarian vein drains to the left renal vein |
| `uterine-tube-right` | Right uterine tube | right | `uterine-tube` | Right-sided location text, right ovary landmark |
| `uterine-tube-left` | Left uterine tube | left | `uterine-tube` | Left-sided location text, left ovary landmark |

Because the parents are `reviewed` and the children are drafts, the app will show the children as pending expert review. The text must not be called expert-approved until an anatomist signs it off.

## 4. Proposed objectMap changes (asset `hubmap-female-repro`, 8 values, no key added or removed)

```
hm_ovary_r              ovary        -> ovary-right
hm_ovary_l              ovary        -> ovary-left
hm_tube_infundibulum_r  uterine-tube -> uterine-tube-right
hm_tube_ampulla_r       uterine-tube -> uterine-tube-right
hm_tube_isthmus_r       uterine-tube -> uterine-tube-right
hm_tube_infundibulum_l  uterine-tube -> uterine-tube-left
hm_tube_ampulla_l       uterine-tube -> uterine-tube-left
hm_tube_isthmus_l       uterine-tube -> uterine-tube-left
```
Unchanged: `hm_tube_intramural -> uterine-tube` (the intramural part sits inside the uterine wall and is not sided), `hm_fimbriae_{l,r} -> fimbriae-of-uterine-tube`, `hm_uterus_* -> uterus`, `hm_cervix* -> cervix`. No mesh file is touched.

## 5. Why old ids keep working

- The three old records still exist, unchanged. Anything that stores `ovary`, `uterine-tube` or `uterus` (lessons, quizzes, bookmarks, search history, deep links) still resolves.
- The new records point at the old ones through `parentId`. The viewer already expands a parent id to its children for selection, focus and isolation.
- References to the old ids today: `ovary` (4 in the viewer, 2 in the lab page, 8 in the app index, 6 in the manifest, 1 in i18n) and `uterine-tube` and `uterus` similarly. All stay valid.

Checked in a real browser on the migrated scratch copy, at 393 px:

| Check | Result |
|---|---|
| Focus and isolate `ovary` | Both ovaries drawn, same picture as before |
| Focus and isolate `uterine-tube` | Both tubes drawn, same picture as before |
| Isolate `ovary-right`, `ovary-left`, `uterine-tube-right`, `uterine-tube-left` | One side only |
| Tap a mesh | Viewer-left ovary selects `ovary-right`, viewer-right ovary selects `ovary-left` (anterior view, so correct) |
| Tap a tube | Selects `uterine-tube-right` or `-left` |
| Search "right ovary", "left uterine tube", "right fallopian" (synonym), "ovary", "uterine tube" | New records found, parents still listed |
| Breadcrumb | Human body > Reproductive system > Ovary > Right ovary |
| Page errors | None |

Known small differences:
1. Tapping an ovary used to select the aggregate `ovary`; it now selects the side-specific record. The aggregate remains reachable from search and the breadcrumb.
2. The on-screen label for the aggregate "Uterine tube" now anchors on the other tube.
3. The new records have no Persian/French/Arabic translations (translation is out of scope); they fall back to English.

## 6. Dry run

`python3 source/migrate_repro_split.py .` (default is dry run, writes nothing). Current result (re-run on the 7 Dec tree after the levator ani change): see the numbers in `experimental/stage5/migration_dry_run.txt`, 0 failures. Output: `experimental/stage5/migration_dry_run.txt`. It proves:
- the four ids are not used anywhere in the app;
- only the 8 listed objectMap values differ, every other entry is identical;
- record count 1,549 to 1,553, none removed;
- the five existing female reproductive records are byte-identical afterwards;
- every objectMap target resolves to a record;
- the migrated chunk passes a JavaScript syntax check.

## 7. Rollback plan

1. Before applying: nothing to undo.
2. After applying, before commit: `python3 source/migrate_repro_split.py . --rollback --write`. It is the exact inverse. Tested on the scratch copy: the manifest returned byte-identical to the original (sha256 compared).
3. After commit: `git revert <migration commit>`.
4. Cache: bump the chunk suffix again with `source/bump.py` and raise the service-worker version, so devices do not keep the migrated chunk.

## 8. To apply (only after your approval)

```
python3 source/migrate_repro_split.py . --write
python3 source/bump.py . b209 assetManifest-D3o27EUe-b207.js
# sw.js const V: av-v173 -> av-v174
node tests/stage4_regression.js . <stage3 tree> <outDir>   # its two hard-coded record-count checks (1,783) must be updated to 1,787
```
