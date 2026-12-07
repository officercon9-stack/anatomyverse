# Stage 3: commissioning specification and request for a non-binding quotation (DRAFT, NOT SENT)

> **Regrouped on 7 Dec 2026:** the same items are now split into five priority packages in `COMMISSIONING_PACKAGES.md`, with supplier list and draft emails in `COMMISSIONING_SUPPLIERS_AND_RFQ_EMAILS.md`. Use those to request quotes; this file stays as the record of why each item is needed.


7 Dec 2026. Nothing has been sent, bought or commissioned. A quote that comes back is information only; any order needs the owner's approval. This replaces the item list of `STAGE2A_COMMISSIONING_RFQ.md` (its supplier sources, comparison sheet and acceptance tests still apply).

## Why these items are commissioned
A scan of the whole Z-Anatomy model, the HuBMAP releases checked in Stage 1B and the app's own assets found no licensed mesh for them. BodyParts3D 3.0 stays excluded until the licence for those exact files is confirmed.

## Items, node names and app ids (please keep the names)
| # | Structure | Node name(s) | Proposed record id |
|---|---|---|---|
| 1 | Scrotal skin with rugae and median raphe | `scrotal_skin` | `scrotal-skin` |
| 2 | Dartos fascia and muscle | `dartos` | `dartos-fascia` |
| 3 | Scrotal septum | `scrotal_septum` | `scrotal-septum` |
| 4 | External spermatic fascia | `ext_spermatic_fascia_l/_r` | `external-spermatic-fascia-left/right` |
| 5 | Cremaster muscle and fascia | `cremaster_l/_r` | `cremaster-left/right` |
| 6 | Internal spermatic fascia | `int_spermatic_fascia_l/_r` | `internal-spermatic-fascia-left/right` |
| 7 | Tunica vaginalis: parietal and visceral layers, with the cavity | `tunica_vaginalis_parietal_l/_r`, `tunica_vaginalis_visceral_l/_r`, `tunica_vaginalis_cavity_l/_r` | `tunica-vaginalis-left/right` plus layer ids |
| 8 | Cremasteric vessels | `cremasteric_artery_l/_r`, `cremasteric_vein_l/_r` | `cremasteric-artery-left/right`, `cremasteric-vein-left/right` |
| 9 | Pampiniform venous plexus (the whole plexus, not one vein) | `pampiniform_plexus_l/_r` | `pampiniform-plexus-left/right` |
| 10 | Bulbourethral (Cowper) glands with ducts into the bulbar urethra | `bulbourethral_gland_l/_r`, `bulbourethral_duct_l/_r` | `bulbourethral-gland-left/right`, `bulbourethral-duct-left/right` |
| 11 | Flaccid penis: skin, prepuce, glans, dartos and superficial fascia, Buck's fascia, tunica albuginea, corpora cavernosa, corpus spongiosum, bulb and crura, suspensory ligament | one node per structure, suffix `_flaccid` | `*-flaccid` |
| 12 | Perineal muscles: bulbospongiosus, ischiocavernosus, superficial transverse perineal, deep transverse perineal, external urethral sphincter | `bulbospongiosus_l/_r`, `ischiocavernosus_l/_r`, `sup_transverse_perineal_l/_r`, `deep_transverse_perineal_l/_r`, `ext_urethral_sphincter` | `bulbospongiosus-left/right`, etc. |

We supply reference meshes to fit to: testes, epididymides, prostate, seminal vesicles, bladder, male urethra, the Z-Anatomy erect penis set, pelvis, levator ani (already in the app as `pelvic-floor-muscles-left/right`), and the new Z-Anatomy testicular vessels and genital-branch nerve.

## Technical requirements
- Frame: metres, Y up, +Z anterior, +X patient's left.
- One closed, separately named mesh per node; no merged structures; no holes, non-manifold edges or degenerate faces; real anatomical proportions. No enlargement to make small structures visible; we handle visibility with a magnified view.
- The flaccid penis must be modelled as resting anatomy, not a shrunk or bent copy of the erect set. It must share the corpora, bulb, crura and glans naming so erect and flaccid views can be switched.
- Layers must nest correctly around the supplied testes and epididymides without intersecting them.
- Android budget: about 25,000 triangles for items 1 to 10 together, about 12,000 for item 11 and about 6,000 for item 12, confirmed by testing in the app.
- Delivery: GLB plus source files (Blender, ZBrush or equivalent), a node-name list and the reference list used.

## Anatomical review
A named qualified anatomist or urologist must review the models before delivery. Please name the reviewer and their qualification, and say how the review will be documented (a signed review sheet). We will not describe any model as expert-reviewed without that document.

## Rights
Original work only; no scans, stock models or AI-generated geometry unless declared and licensed. A licence or assignment allowing us to use, modify, redistribute and sell the models inside the app and its repository, commercially, with no ShareAlike or non-commercial terms. Please state any attribution wording you require.

## Please include in your quote
Price per item and for the package; currency and payment terms; delivery time; revision rounds; reviewer and review cost; licence terms; exclusions and assumptions.

## Draft message to suppliers
Subject: Request for a non-binding quotation: male genital and perineal anatomy models for an educational app

Hello [Name], I develop "3D Anatomy", an Android app for medical and health-science students. I would like a non-binding quotation, timeline and portfolio for the 12 items in the attached specification: real-time anatomical models with separate named meshes, delivered with source files, reviewed by a named qualified anatomist, with commercial modify-and-redistribute rights. This is not an order. Thank you, [Name], [contact]
