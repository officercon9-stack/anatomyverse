# Commissioning specification in five priority packages (DRAFT, NOT SENT)

7 Dec 2026. **Nothing has been sent, bought or commissioned.** A quote that comes back is information only. Any order or payment needs the owner's written approval.
This replaces the single item list in `STAGE4_COMMISSIONING_SPEC.md` (23 female items) and `STAGE3_COMMISSIONING_SPEC.md` (12 male items) by regrouping the same 35 line items into five packages, so each can be quoted, ordered and accepted on its own. The two older files stay as the record of why each item is needed.

## Why these are commissioned
Checked in Stages 3 and 4: no licensed mesh with clear provenance exists for these structures.
- Z-Anatomy has no female organs and none of the scrotal layers, flaccid penis, glands or perineal muscles.
- The HuBMAP Visible Human Female set has the uterus, tubes, ovaries and bladder only.
- NIH 3DPX-017321 v3 is one merged mesh with no provenance. The Geneva/HUG models and BodyParts3D 3.0 are excluded until their licences are confirmed for the exact files.
- The app's current vulva, clitoris, vagina and female urethra are generated schematic shapes, labelled "Schematic 3D shape".

## Package overview and priority

| Priority | Package | Items | Why this order | Triangle budget (Android) |
|---|---|---|---|---|
| 1 | **A. Female external genitalia and clitoris** | F1 to F14 | Largest visible gap; today shown only as generated shapes | about 22,000 |
| 2 | **B. Female vagina and supporting anatomy** | F15, F19, F22, F23 | Completes the female pelvis; fits to Package A and the HuBMAP cervix | about 15,500 |
| 3 | **C. Male scrotal layers and spermatic cord** | M1 to M9 | Needed to finish the male reproductive pathway | about 22,000 |
| 4 | **D. Flaccid penis and bulbourethral glands** | M10, M11 | Resting anatomy beside the erect set already in the app | about 15,000 |
| 5 | **E. Remaining supporting structures** | F16, F17, F18, F20, F21, M12 | Adds depth (uterine wall layers, urethra, perineal muscles) | about 18,000 |

Budgets agree with the earlier specs (female items 1 to 15 about 30,000, items 16 to 23 about 20,000; male items 1 to 10 about 25,000, item 11 about 12,000, item 12 about 6,000). They are confirmed by loading the models in the app on a phone before acceptance.
Packages A and B should go to the same supplier if possible (the vagina must meet the vestibule and cervix). Packages C and D likewise. Package E can be split by sex.

## Coverage check (every line item sits in exactly one package)
`F` = Stage 4 female list (23 items), `M` = Stage 3 male list (12 items).

| Package | Female refs | Male refs | Count |
|---|---|---|---|
| A | F1 F2 F3 F4 F5 F6 F7 F8 F9 F10 F11 F12 F13 F14 | | 14 |
| B | F15 F19 F22 F23 | | 4 |
| C | | M1 M2 M3 M4 M5 M6 M7 M8 M9 | 9 |
| D | | M10 M11 | 2 |
| E | F16 F17 F18 F20 F21 | M12 | 6 |
| **Total** | **23** | **12** | **35** |

## Common terms (apply to every package)

**Technical**
- Frame: metres, Y up, +Z anterior, +X patient's left. Origin and orientation of the reference meshes we supply.
- One closed, separately named mesh per node (names below). No merged structures, no holes, non-manifold edges or degenerate faces. Left and right are separate nodes, not mirrored copies sharing one mesh.
- Real adult anatomical proportions. No enlargement to make small structures visible; the app handles that with a magnified view. No cylinders, spheres or star shapes standing in for organs.
- Delivered as an uncompressed GLB (we apply meshopt compression ourselves). Vertex colours or one small material per node; no textures needed. Triangle count per node and per package reported.
- Nodes must nest correctly around the reference meshes we supply without intersecting them (list per package).
- Variation: where anatomy varies naturally (size, shape, colour), supply a neutral default and describe the range used.

**Source files and documentation**
- Native source files (Blender, ZBrush, Maya or equivalent) with a layered project, plus the node-name list, the reference list (textbooks, atlases, papers, specimens or datasets) used for each structure, and a one-page method note stating how each mesh was made (sculpted, retopologised, segmented from a named dataset).
- Any dataset or scan used must be named, with its licence and, for human data, the consent basis. No identifiable individual's scan without documented consent.

**Commercial rights**
- A written licence or assignment allowing us to use, modify, redistribute and sell the models inside the app and its repository, commercially, worldwide, perpetually, irrevocably, with no ShareAlike or non-commercial terms. Sublicensing to app stores and users as part of the app.
- Original work only. No stock models, scans, or AI-generated geometry unless declared in advance and separately licensed. The supplier warrants that they hold the rights they grant.
- Attribution: the supplier states the exact wording they require (or "none"). We will show it in the app's credits and in `THIRD_PARTY_ASSETS.md`.

**Named anatomist review**
- A named, qualified reviewer (anatomist, gynaecologist, urologist or urogynaecologist as the package requires) checks every mesh against the cited references before delivery. The supplier names the reviewer and qualification, states the scope, and delivers a signed review sheet listing each node reviewed and any corrections made.
- One correction round is included in the price. Until the signed sheet is received and accepted, the app marks every record `pending-expert-review` and does not describe the model as expert-reviewed.

**Please include in the quote (non-binding)**
Price per item and per package; currency and payment terms (milestone payments, none before we approve the order); delivery time; number of revision rounds; reviewer fee; licence terms; exclusions and assumptions; a portfolio of comparable anatomical work. An unpaid sample is not required.

## Reference meshes we supply
HuBMAP uterus, tubes, ovaries, bladder; Z-Anatomy bladder, rectum, male urethra, erect penis set, testes, epididymides, prostate, seminal vesicles, testicular vessels and genital-branch nerve; the app pelvis; the twelve Z-Anatomy pelvic-floor muscles (Stage 4); the legacy levator ani is retired from the default scene and not a reference.

---

## Package A. Female external genitalia and clitoris (priority 1)
Reviewer: gynaecologist or anatomist with pelvic-floor and vulval anatomy experience.
Fit to: app pelvis, pubic arch, pubic symphysis, Z-Anatomy pelvic-floor muscles.

| Ref | Structure | Node name(s) | Proposed record id |
|---|---|---|---|
| F1 | Mons pubis (skin and fat pad) | `mons_pubis` | `mons-pubis` (exists; replace shape) |
| F2 | Labia majora, right and left | `labium_majus_l/_r` | `labia-majora-left/right` |
| F3 | Labia minora, right and left | `labium_minus_l/_r` | `labia-minora-left/right` |
| F4 | Clitoral glans | `clitoral_glans` | `clitoral-glans` |
| F5 | Clitoral body | `clitoral_body` | `clitoral-body` |
| F6 | Clitoral crura, right and left | `clitoral_crus_l/_r` | `clitoral-crus-left/right` |
| F7 | Vestibular bulbs, right and left | `vestibular_bulb_l/_r` | `vestibular-bulb-left/right` |
| F8 | Clitoral hood (prepuce) and frenulum | `clitoral_hood` | `clitoral-hood` |
| F9 | Vestibule of the vagina | `vestibule_of_vagina` | `vestibule-of-vagina` |
| F10 | External urethral opening | `ext_urethral_opening` | `external-urethral-orifice` (exists) |
| F11 | Vaginal opening with hymenal tissue | `vaginal_introitus`, `hymen` | `vaginal-opening` (exists), `hymen` |
| F12 | Greater vestibular (Bartholin) glands and ducts, right and left | `bartholin_gland_l/_r`, `bartholin_duct_l/_r` | `greater-vestibular-gland-left/right`, `greater-vestibular-duct-left/right` |
| F13 | Paraurethral (Skene) glands, right and left | `skene_gland_l/_r` | `paraurethral-gland-left/right` |
| F14 | Perineal body | `perineal_body` | `perineal-body` |

Package-specific requirements
- The clitoris is one whole organ: glans, body, two crura, two vestibular bulbs and hood, at published adult dimensions, with the crura and bulbs lying along the pubic arch and beside the vaginal opening as in the cited references.
- Hymenal tissue: one neutral, thin mucosal fold at the vaginal opening, with a written note that its form varies and is not a sign of any history. Supply two variants if cost allows. The app will not present one appearance as universal.
- External genital anatomy varies in size, shape and colour. Supply a neutral default and describe the range used.
- Surfaces: skin, mucosa and glandular tissue as separate nodes where they differ. Ducts as closed tubes with real calibre.
- Budget about 22,000 triangles for the package.

## Package B. Female vagina and supporting anatomy (priority 2)
Reviewer: gynaecologist or urogynaecologist.
Fit to: Package A vestibule and vaginal opening, HuBMAP cervix, Z-Anatomy bladder and rectum, the app pelvis and pelvic-floor muscles.

| Ref | Structure | Node name(s) | Proposed record id |
|---|---|---|---|
| F15 | Vagina: walls, fornices and rugae, from vestibule to cervix | `vagina_wall`, `vaginal_fornix_*` | `vagina` (exists; replace shape) |
| F19 | Uterine ligaments: broad (mesosalpinx, mesovarium, mesometrium), round, ovarian, suspensory ligament of the ovary, uterosacral, cardinal (transverse cervical) | one node each, `_l/_r` | one record each, `-left/-right` |
| F22 | Pelvic fascia: endopelvic fascia, vesicovaginal and rectovaginal septa, perineal membrane | one node each | one record each |
| F23 | Puborectalis (not in Z-Anatomy), completing the levator ani set | `puborectalis_l/_r` | `puborectalis-left/right` |

Package-specific requirements
- The vagina is a collapsed-wall organ with a closed outer surface and a defined lumen, meeting the cervix at the fornices without gaps or overlap with the HuBMAP cervix and the bladder base.
- Ligaments and fascia are thin. Model true thickness (no inflation); where a structure is under 1 mm, state the thickness used. Ligament attachments must reach the cited bone, organ or wall.
- Puborectalis fits the supplied pelvic-floor muscles and forms the sling behind the anorectal junction.
- Budget about 15,500 triangles: vagina 8,000, ligaments 4,000, fascia 2,500, puborectalis 1,000.

## Package C. Male scrotal layers and spermatic cord (priority 3)
Reviewer: anatomist or urologist.
Fit to: the supplied testes, epididymides, prostate, testicular vessels and genital-branch nerve (layers must nest around them without intersecting).

| Ref | Structure | Node name(s) | Proposed record id |
|---|---|---|---|
| M1 | Scrotal skin with rugae and median raphe | `scrotal_skin` | `scrotal-skin` |
| M2 | Dartos fascia and muscle | `dartos` | `dartos-fascia` |
| M3 | Scrotal septum | `scrotal_septum` | `scrotal-septum` |
| M4 | External spermatic fascia | `ext_spermatic_fascia_l/_r` | `external-spermatic-fascia-left/right` |
| M5 | Cremaster muscle and fascia | `cremaster_l/_r` | `cremaster-left/right` |
| M6 | Internal spermatic fascia | `int_spermatic_fascia_l/_r` | `internal-spermatic-fascia-left/right` |
| M7 | Tunica vaginalis: parietal and visceral layers, with the cavity | `tunica_vaginalis_parietal_l/_r`, `tunica_vaginalis_visceral_l/_r`, `tunica_vaginalis_cavity_l/_r` | `tunica-vaginalis-left/right` plus layer ids |
| M8 | Cremasteric vessels | `cremasteric_artery_l/_r`, `cremasteric_vein_l/_r` | `cremasteric-artery-left/right`, `cremasteric-vein-left/right` |
| M9 | Pampiniform venous plexus (the whole plexus, not one vein) | `pampiniform_plexus_l/_r` | `pampiniform-plexus-left/right` |

Package-specific requirements
- Layers as separate closed nested shells in the correct order from skin inward. The tunica vaginalis cavity is a closed space so a section view is possible.
- The pampiniform plexus is modelled as the plexus it is, with its connection to the testicular vein (supplied) at the deep inguinal ring end.
- Budget about 22,000 triangles.

## Package D. Flaccid penis and bulbourethral glands (priority 4)
Reviewer: anatomist or urologist.
Fit to: the Z-Anatomy male urethra and erect penis set, prostate, pelvis.

| Ref | Structure | Node name(s) | Proposed record id |
|---|---|---|---|
| M10 | Bulbourethral (Cowper) glands with ducts into the bulbar urethra | `bulbourethral_gland_l/_r`, `bulbourethral_duct_l/_r` | `bulbourethral-gland-left/right`, `bulbourethral-duct-left/right` |
| M11 | Flaccid penis: skin, prepuce, glans, dartos and superficial fascia, Buck's fascia, tunica albuginea, corpora cavernosa, corpus spongiosum, bulb and crura, suspensory ligament | one node per structure, suffix `_flaccid` | `*-flaccid` |

Package-specific requirements
- The flaccid penis is resting anatomy, not a shrunk or bent copy of the erect set. It must share the corpora, bulb, crura and glans naming so the app can switch between erect and flaccid views.
- The glands are small (pea-sized). Real size; the ducts must reach the bulbar urethra supplied.
- Budget about 15,000 triangles: glands and ducts 3,000, flaccid penis 12,000.

## Package E. Remaining supporting structures (priority 5)
Reviewer: gynaecologist or anatomist (female items); anatomist or urologist (male item).
Fit to: HuBMAP uterus and ovaries, Z-Anatomy bladder and rectum, the app pelvis, pelvic-floor muscles.

| Ref | Structure | Node name(s) | Proposed record id |
|---|---|---|---|
| F16 | Uterine wall as three separate closed layers: endometrium, myometrium, perimetrium | `endometrium`, `myometrium`, `perimetrium` | same ids |
| F17 | Uterine cavity (as a space) and cervical canal | `uterine_cavity`, `cervical_canal` | `uterine-cavity`, `cervical-canal` |
| F18 | Ovarian follicles and corpus luteum (a typical set, labelled illustrative) | `follicle_*`, `corpus_luteum` | `ovarian-follicle` (group), `corpus-luteum` |
| F20 | Female urethra (about 4 cm, bladder neck to vestibule) and its sphincters | `urethra_female`, `ext_urethral_sphincter` | `urethra` (exists), `external-urethral-sphincter` |
| F21 | Perineal muscles (female forms): bulbospongiosus, ischiocavernosus, superficial and deep transverse perineal | `_l/_r` each | `bulbospongiosus-left/right`, etc. |
| M12 | Perineal muscles (male forms) and external urethral sphincter | `bulbospongiosus_l/_r`, `ischiocavernosus_l/_r`, `sup_transverse_perineal_l/_r`, `deep_transverse_perineal_l/_r`, `ext_urethral_sphincter` | same ids, male forms |

Package-specific requirements
- Uterus: anteverted, anteflexed default position. The three wall layers nest exactly around the supplied HuBMAP uterus and the cavity is a closed internal surface, so a section view is possible.
- Follicles and corpus luteum: one typical set, labelled illustrative, at published sizes.
- Perineal muscles differ between the sexes. Please quote both sexes together if one artist does the work, and keep node names identical apart from the record id suffix the app adds. The existing Stage 4 pelvic-floor muscles are not part of this package.
- Budget about 18,000 triangles: uterine layers 5,000, cavity and canal 1,500, follicles 1,500, female urethra and sphincter 1,200, female perineal muscles 2,800, male perineal muscles and sphincter 6,000.

---

## Acceptance tests (the same for every package)
1. Every node in the table exists with the exact name, is closed and manifold, and loads in the app with no console errors.
2. Triangle counts within the stated budget; load time and memory on a mid-range Android phone not worse than the current build by more than the budget implies.
3. Meshes sit in the correct place against the reference meshes (no intersections larger than 1 mm except where anatomy makes them touch), checked in the app in both sexes' views.
4. Signed anatomist review sheet received, covering every node, with corrections done.
5. Licence or assignment signed, source files and method note delivered.
Only after all five does the app move a record out of `pending-expert-review`, and only on the owner's instruction.
