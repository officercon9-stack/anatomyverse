# Asset acquisition and integration pipeline

How a scientific 3D anatomical model gets from a public repository into this
app, and how to repeat it for a structure that is not here yet. Every step is a
script you can run; nothing in this document is a description of work done by
hand.

Nothing here changes the app. The pipeline writes to `pipeline/` and to a cache
outside the repository. Integration into the app is a separate, deliberate step
(section 7) that needs the owner's approval.

---

## 0. What is in the box

| path | what it is |
|---|---|
| `pipeline/registry/sources.json` | the upstream projects, their licences, and where that licence is stated |
| `pipeline/registry/wanted.json` | what we are trying to acquire and from where |
| `pipeline/acquire.py` | fetches it, checksums it, and records honestly what failed |
| `pipeline/registry/acquisition_log.json` | what was actually fetched (generated) |
| `pipeline/registry/MANUAL_DOWNLOADS.md` | exact instructions for anything this machine cannot reach (generated) |
| `pipeline/blender_convert.py` | the Blender conversion factory |
| `pipeline/glb.py` | reads a `.glb` without a 3D library |
| `pipeline/compare_glb.py` | is file B the same geometry as file A, and moved how |
| `pipeline/asset_register.py` | builds and validates the register |
| `pipeline/registry/asset_register.json` / `ASSET_REGISTER.md` | the register (generated) |
| `tools/workbench/` | the preview workbench, a standalone three.js viewer |
| `pipeline/workbench_shots.js` | drives the workbench headlessly and saves views |
| `tests/pipeline_test.py` | the checks that stop a licensing or provenance mistake shipping |

Requirements: Python 3 with `bpy` (Blender 5.3 as a module) and `numpy`, Node,
and Playwright's Chromium for the screenshots. Blender is importable in this
project's build environment; `python3 -c "import bpy"` tells you if it is in
yours.

---

## 1. Decide what you want, and say where it would come from

Add an entry to `pipeline/registry/wanted.json`:

```json
{
  "id": "hubmap-v1.3-female-pelvis",
  "structure": "Female bony pelvis (Visible Human Female)",
  "source_key": "hubmap-ccf",
  "channel": "git",
  "repo": "hubmapconsortium/ccf-releases",
  "path": "v1.3/models/VH_F_Pelvis.glb",
  "dest": "hubmap/VH_F_Pelvis.glb",
  "licence_page": "https://github.com/hubmapconsortium/ccf-releases"
}
```

`source_key` must already exist in `pipeline/registry/sources.json`. If the
project is new, add it there first, with the page where its licence is actually
stated. An entry with no evidence cannot be classified better than E.

Channels: `http` for a direct URL, `git` for a path inside a public GitHub
repository, `manual` for a host this machine cannot reach.

## 2. Fetch it

```
python3 pipeline/acquire.py plan      # what would be fetched
python3 pipeline/acquire.py fetch     # fetch everything not already here
python3 pipeline/acquire.py verify    # re-check the checksums on disk
```

Downloads go to `$AV_ACQUIRE_CACHE` (default `~/acq/downloads`), outside the
repository, so upstream files are never committed by accident.

A target is only ever recorded as `downloaded` when the bytes are on disk and
their sha256 was computed from them. Anything unreachable is written into
`pipeline/registry/MANUAL_DOWNLOADS.md` with the page, the file name and the
destination, so the download can be done by hand and verified with the same
command.

In this environment: GitHub (git and raw) is reachable, so the HuBMAP CCF
library downloads directly. `lifesciencedb.jp` (BodyParts3D) is refused by the
outbound proxy, so it goes to the manual manifest.

## 3. Convert it

```
# look before you touch anything
python3 pipeline/blender_convert.py inspect SOURCE --filter 'uterus|ovary'

# pull named structures out of a .blend, .fbx, .obj, .stl, .ply, .glb
python3 pipeline/blender_convert.py extract SOURCE \
    --names 'Coccygeus muscle.l,Coccygeus muscle.r' \
    --out out.glb --report out.json

# convert a whole file, reducing polygons where it is safe
python3 pipeline/blender_convert.py convert SOURCE --out out.glb --ratio 0.4 \
    --report out.json
```

What it guarantees:

- **The source is never written to.** Every report carries `source_untouched`,
  checked by comparing the file's modification time before and after.
- **Names survive.** A node name is how the app finds a structure, so the
  exported node carries the source object's exact name. Blender's habit of
  appending `.001` is undone deliberately.
- **Thin and small structures are not decimated.** Anything matching
  `nerve|vessel|artery|vein|duct|tube|membrane|ligament|fimbria|plexus|cord`
  is protected by name; anything whose smallest bounding-box side is under 6%
  of its largest is protected as a sheet or a thread; nothing goes below 400
  faces. Each decision, and its reason, is in the report.
- **Geometry is inspected**: vertices, faces, non-manifold edges, boundary
  edges, loose vertices, degenerate faces, signed volume (so inverted normals
  show up), watertightness, bounding box and centre, per structure.

## 4. Look at it before you believe it

```
node pipeline/workbench_shots.js --a NEW.glb --b EXISTING.glb \
     --name mything --views front,left,top \
     --licence "CC BY 4.0 - ..." --source "where it came from"
```

Or open `tools/workbench/index.html?a=../../models/x.glb` in a browser and use
it directly: rotate and zoom, the six orthogonal views, a cross-section slider,
wireframe, transparency, flat shading, per-structure show/hide, shift-click to
isolate one structure, "Compare L/R" to show only paired structures, and an
overlay of a second file in green. The panel reports how many structures and
triangles are shown and the size in millimetres; the footer shows the licence
you passed and whatever credit is embedded in the file itself.

The headless run writes a PNG per view plus a JSON of the same numbers, so a
report and its pictures cannot drift apart.

To ask the sharper question — is this the same geometry as what we already
ship?

```
python3 pipeline/compare_glb.py models/existing.glb new.glb
```

It matches structures by name (tolerating `.l`/`-left`/`.001`), compares
triangle counts, fits both a similarity and an affine transform, and reports
the sorted bounding-box extents, which do not depend on vertex order. Read the
verdict at the end: a large per-vertex residual with consistent extents means
the two exports simply number their vertices differently.

## 5. Register it

```
python3 pipeline/asset_register.py build
```

This regenerates `pipeline/registry/asset_register.json` and
`ASSET_REGISTER.md` from the compiled manifest, the files on disk and
`sources.json`. For each asset it records the source project and release,
download page, licence and the evidence for it, commercial use, share-alike,
attribution text, modification and redistribution permission, sha256, byte
size, triangle and node counts, bounding box, whether the file carries an
embedded credit, and a classification:

| class | meaning |
|---|---|
| A | approved for commercial integration |
| B | commercial use permitted subject to conditions |
| C | permission required |
| D | non-commercial only — must not ship |
| E | licence unclear — reject for now |

The rule that matters: **an asset whose licence string maps to no known source
is classified E, never approved by default**, and a file holding material from
more than one source takes the strictest classification of the two.

As of this commit: 18 class A, 35 class B, 1 class E (the deliberate
placeholder that bundles no file). Nothing in C or D.

## 6. Pass the gates

```
python3 tests/pipeline_test.py          # 18 checks
python3 tests/stage5_integrity.py . BASELINE
node tests/stage4_regression.js . BASELINE OUT
```

A model does not enter the app until all of these hold:

1. Provenance and licence verified, with the evidence recorded in `sources.json`.
2. File integrity: sha256 recorded, and the register's checksum still matches.
3. Correct anatomical identification, by a named person, written down.
4. Geometry inspected: the conversion report read, not just generated.
5. Orientation and laterality checked in the workbench (left is the patient's left).
6. Scale and position checked against the app's frame (metres, Y up, +Z anterior).
7. Looked at in the workbench, from at least front, left and top.
8. Rendered on a phone-width layout (360, 393 and 412 px) on a real device.
9. Selection, isolation and restore tested in the app.
10. Attribution: the credit embedded in the file (`source/embed_credit.py`) and
    the entry present on the in-app credits page.

A technically valid GLB is not a scientifically accurate model. The register
marks what has been verified and what has not, and a record stays
`pending-expert-review` until a named anatomist has signed it off. **Nothing
is described as expert-reviewed without that sign-off.**

Note for anything newly acquired: the upstream HuBMAP files carry no
`asset.copyright` of their own. Step 10 is not optional.

## 7. Integrate it (needs approval)

Integration is deliberately not automatic. When a model has passed section 6:

- Keep existing database IDs. Do not renumber a structure to make a new asset
  fit; map the asset's node names onto the IDs that already exist.
- Preserve parent/child relationships, left and right designations, and the
  lesson, quiz and search entries that point at those IDs.
- Write the migration as a script with a dry run, a validation pass and a
  rollback, in the style of `source/migrate_repro_split.py`.
- Keep the model it replaces in the repository as a reversible fallback until
  the replacement has been through section 6 on a real device.
- Re-run `pipeline/asset_register.py build` and the three test suites.
- Bump the chunk hash with `source/bump.py` and the service-worker version, or
  browsers will serve a stale mixture.

## 8. What the sources actually contain

Checked by listing every file in every release, not by assumption:

- **HuBMAP CCF 3D Reference Object Library** (v1.0–v2.0): 55 reference objects at
  the largest release. It has the uterus, both ovaries, both fallopian tubes,
  bladder, ureters, female and male bony pelvis, placenta, prostate, heart,
  lungs, liver, kidneys, spleen, pancreas, thymus, eyes, knees, skin, spinal
  cord, large and small intestine, mammary glands, lymph node and brain.
  **It has no vulva, labia, clitoris, vestibular bulb, vagina or female
  urethra.**
- **Z-Anatomy `Startup.blend`**: a male-based atlas. A scan for
  `clitoris|labium|vulva|vagina|vestibule|perineum|bulbospongiosus|
  ischiocavernosus|urethra|uterus|ovary|fallopian|fimbria` and the uterine
  ligaments returns only facial "labii" muscles, the inner-ear vestibule,
  vestibulospinal tracts, the sphenoid's vaginal process, and two label anchors
  with no geometry ("Perineal muscles", "Regions of perineum").
  **It has no female reproductive anatomy at all.**
- **BodyParts3D 2.1**: the source of the limb, organ and brain meshes already
  here. Release 3.0 is excluded until the licence of the exact files is
  confirmed.

So for the external female genital structures there is no licensed scientific
mesh to acquire from these sources. That is why those structures are specified
for commissioning (`COMMISSIONING_PACKAGES.md`) rather than searched for
indefinitely, and why the current shapes stay marked as schematic.

## 9. Worked examples in this repository

| what | command | result |
|---|---|---|
| Reproduce a shipped asset from the original `.blend` | `blender_convert.py extract Startup.blend --names '...' --out demo_z_pelvic_floor.glb` | 12 structures, 15,800 triangles — identical to `models/zanatomy-pelvic-floor.glb`, all watertight, 0 non-manifold edges |
| Download and optimise a HuBMAP organ | `acquire.py fetch hubmap-v1.2-uterus` then `blender_convert.py convert ... --ratio 0.4` | 37,184 → 15,621 triangles, 909 KB → 384 KB; abdominal ostium and both cervical os kept whole |
| Acquire something new and look at it | `acquire.py fetch hubmap-v1.3-female-pelvis` then `workbench_shots.js` | 14 named bones, 87,448 triangles, CC BY 4.0, inspected only — not integrated |

Reports and screenshots from these runs are in `pipeline/reports/`.
