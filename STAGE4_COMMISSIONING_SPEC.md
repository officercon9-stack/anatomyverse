# Stage 4: commissioning specification and request for a non-binding quotation (DRAFT, NOT SENT)

> **Regrouped on 7 Dec 2026:** the same items are now split into five priority packages in `COMMISSIONING_PACKAGES.md`, with supplier list and draft emails in `COMMISSIONING_SUPPLIERS_AND_RFQ_EMAILS.md`. Use those to request quotes; this file stays as the record of why each item is needed.


7 Dec 2026. Nothing has been sent, bought or commissioned. A quote that comes back is information only; any order needs the owner's approval. It follows the same terms as `STAGE3_COMMISSIONING_SPEC.md` (technical requirements, rights, review and quote contents), which apply here unchanged. Items 1 to 28 below are numbered after the Stage 3 list (1 to 12) only for reference; this document stands alone.

## Why these items are commissioned
Checked in Stage 4 (7 Dec 2026): Z-Anatomy has no female organs at all (its pelvic floor muscles are used); the HuBMAP Visible Human Female set has uterus, uterine tubes, ovaries, bladder and pelvis but no vagina, vulva, clitoris, glands, perineal body, uterine wall layers or ligaments; NIH 3D entry 3DPX-017321 version 3 ("Female Pelvis with Perineal Structures and Musculature", licence CC-BY on the page) is a single merged mesh with an empty "Source Data Details" section, so it cannot supply separate selectable structures and its provenance cannot be confirmed; Geneva/HUG MRI-based models have no published commercial licence and the permission request is unanswered; BodyParts3D 3.0 stays excluded until the licence for those exact files is confirmed. The app's current vulva, clitoris, vagina and female urethra are generated schematic shapes (labelled "Schematic 3D shape").

## Items, node names and proposed record ids (please keep the names)
| # | Structure | Node name(s) | Proposed record id |
|---|---|---|---|
| 1 | Mons pubis (skin and fat pad) | `mons_pubis` | `mons-pubis` (exists; replace shape) |
| 2 | Labia majora, right and left | `labium_majus_l/_r` | `labia-majora-left/right` |
| 3 | Labia minora, right and left | `labium_minus_l/_r` | `labia-minora-left/right` |
| 4 | Clitoral glans | `clitoral_glans` | `clitoral-glans` |
| 5 | Clitoral body | `clitoral_body` | `clitoral-body` |
| 6 | Clitoral crura, right and left | `clitoral_crus_l/_r` | `clitoral-crus-left/right` |
| 7 | Vestibular bulbs, right and left | `vestibular_bulb_l/_r` | `vestibular-bulb-left/right` |
| 8 | Clitoral hood (prepuce) and frenulum | `clitoral_hood` | `clitoral-hood` |
| 9 | Vestibule of the vagina | `vestibule_of_vagina` | `vestibule-of-vagina` |
| 10 | External urethral opening | `ext_urethral_opening` | `external-urethral-orifice` (exists) |
| 11 | Vaginal opening with hymenal tissue (a neutral, non-universal form; see below) | `vaginal_introitus`, `hymen` | `vaginal-opening` (exists), `hymen` |
| 12 | Greater vestibular (Bartholin) glands and ducts, right and left | `bartholin_gland_l/_r`, `bartholin_duct_l/_r` | `greater-vestibular-gland-left/right`, `greater-vestibular-duct-left/right` |
| 13 | Paraurethral (Skene) glands, right and left | `skene_gland_l/_r` | `paraurethral-gland-left/right` |
| 14 | Perineal body | `perineal_body` | `perineal-body` |
| 15 | Vagina: walls, fornices and rugae, from vestibule to cervix | `vagina_wall`, `vaginal_fornix_*` | `vagina` (exists; replace shape) |
| 16 | Uterine wall as three separate closed layers: endometrium, myometrium, perimetrium | `endometrium`, `myometrium`, `perimetrium` | `endometrium`, `myometrium`, `perimetrium` |
| 17 | Uterine cavity (as a space) and cervical canal | `uterine_cavity`, `cervical_canal` | `uterine-cavity`, `cervical-canal` |
| 18 | Ovarian follicles and corpus luteum (a typical set, labelled illustrative) | `follicle_*`, `corpus_luteum` | `ovarian-follicle` (group), `corpus-luteum` |
| 19 | Uterine ligaments: broad ligament (mesosalpinx, mesovarium, mesometrium), round ligament, ovarian ligament, suspensory ligament of the ovary, uterosacral and cardinal (transverse cervical) ligaments | one node each, `_l/_r` | one record each, `-left/-right` |
| 20 | Female urethra (about 4 cm, from the bladder neck to the vestibule) and its sphincters | `urethra_female`, `ext_urethral_sphincter` | `urethra` (exists), `external-urethral-sphincter` |
| 21 | Perineal muscles: bulbospongiosus, ischiocavernosus, superficial transverse perineal, deep transverse perineal | `_l/_r` each | `bulbospongiosus-left/right`, etc. |
| 22 | Pelvic fascia: endopelvic fascia, vesicovaginal and rectovaginal septa, perineal membrane | one node each | one record each |
| 23 | Puborectalis (not in Z-Anatomy), to complete the levator ani set already added in Stage 4 | `puborectalis_l/_r` | `puborectalis-left/right` |

We supply reference meshes to fit to: the HuBMAP uterus, tubes and ovaries already in the app, the Z-Anatomy bladder and rectum, the app pelvis and the Z-Anatomy pelvic floor muscles added in Stage 4 (frame: metres, Y up, +Z anterior, +X patient's left).

## Anatomical requirements specific to this stage
- Clitoris: modelled as a whole organ (glans, body, two crura, two vestibular bulbs, hood), at published adult dimensions; not as a cylinder or a bump. The crura and bulbs must lie along the pubic arch and beside the vaginal opening as in the cited anatomy references.
- Hymenal tissue: one neutral, thin mucosal fold at the vaginal opening, with a note in the delivery that its form varies and is not a sign of any history. The app will not present one appearance as universal; please supply two variants if cost allows.
- Variation: external genital anatomy varies naturally in size, shape and colour. Please supply a neutral default and describe the range used.
- Uterus: anteverted, anteflexed default position, with the uterine cavity as a closed internal surface so a section view is possible.
- Android budget: about 30,000 triangles for items 1 to 15 together, about 20,000 for items 16 to 23, confirmed by testing in the app.
- Delivery, rights, review, quote contents: as in the Stage 3 spec. A named qualified anatomist or gynaecologist must review before delivery, documented on a signed review sheet; the app will not call a model expert-reviewed without that document.

## Draft message to suppliers
Subject: Request for a non-binding quotation: female reproductive and perineal anatomy models for an educational app

Hello [Name], I develop "3D Anatomy", an Android app for medical and health-science students. I would like a non-binding quotation, timeline and portfolio for the 23 items in the attached specification: real-time anatomical models with separate named meshes, delivered with source files, reviewed by a named qualified anatomist, with commercial modify-and-redistribute rights. This is not an order. Thank you, [Name], [contact]
