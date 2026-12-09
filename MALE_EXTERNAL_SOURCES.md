# Male external genital structures — what the model is built from

The `penis` structure was four raw primitives written directly in code: two
tubes for the corpora cavernosa, one tube for the corpus spongiosum, one
ellipsoid stuck on the end for the glans - all one flat colour, with no root
(crura, bulb) modelled at all.

`source/build_male_external.py` replaces it. Every structure is a surface
swept along an anatomical path, and every dimension below traces to a
published measurement, or is flagged where it is a proportion rather than a
direct measurement. Placement uses landmarks measured out of this app's own
male model (the existing penis, scrotum and testis primitives), so the
structures sit where they used to.

**This is still a schematic model, not scan-derived data.** The records added
are `pending-expert-review` and stay that way until a named anatomist signs
them off.

## Measurements used

| Structure | Built to | Source |
|---|---|---|
| Flaccid pendulous length | 91.6 mm | Veale et al. 2015, *BJU International*, systematic review/meta-analysis of up to 15,521 men |
| Flaccid circumference (mid-shaft) | 93.1 mm | same |
| Glans length (flaccid) | 22.0 mm | Schneider et al. 2001, *Urology* 57:314-8 (the "pro familia" study, 143 adult men, Essen, Germany) |
| Glans diameter at the corona (flaccid) | 30.0 mm | same |

## What is a proportion, not a direct measurement

The crura and the bulb of the penis are not covered by a dedicated
morphometric study the way the shaft and glans are - a search for cadaveric or
MRI series giving their length and width turned up qualitative anatomical
descriptions (e.g. the root as "roughly a third to a half" of the organ) but
no pooled numeric series comparable to Veale 2015 or Schneider 2001. The crus
length (45 mm) and bulb length (28 mm) used here are proportioned from that
standard description, scaled against the measured shaft length, and are
flagged as such in the asset's own attribution text - the same honesty the
female build script uses for the labia majora, which were "fitted to this
model" rather than taken from a single study.

## What was added that the app did not have

`crus-of-penis-left`, `crus-of-penis-right`, `bulb-of-penis`,
`bulbourethral-gland-left`, `bulbourethral-gland-right`.

## What is kept and what is retired

The new asset is `anatomyverse-penis2`. It replaces only the `penis`
structure's old procedural primitive - a single mesh selected by name, not by
`replacesParts` (the usual mechanism appears to already list `penis` under
the pre-existing `zanatomy-organs2` overlay without taking effect; see "Known
limits" below). It is not deleted: setting `localStorage['av.legacyPenis'] =
'1'` brings the old primitive back, the same fallback used for the retired
levator ani and vulva structures.

`corpora-cavernosa`, `corpus-spongiosum` and `glans-penis` are untouched. Those
ids are already mapped, via the existing `zanatomy-organs2` overlay, to an
erect-state model from the Z-Anatomy atlas (CC BY-SA 4.0, derived from
BodyParts3D), used when someone drills into that internal anatomy
specifically; the "Erect anatomical model" badge on those three ids is
correct and unchanged. It was incorrectly also shown on `penis` itself before
this change, since the badge logic keyed off structure id rather than which
asset was active; `penis` now carries the "Schematic 3D shape" badge instead,
matching the labelling already used for the female external structures.

## Known limits

- Surface quality is bounded by what a swept surface can do, the same
  limit noted in `FEMALE_EXTERNAL_SOURCES.md`.
- The `zanatomy-organs2` overlay's `replacesParts` already lists `penis`,
  and in principle should have hidden the old procedural primitive on its
  own wherever that GLB loads successfully - but screenshot testing during
  this change showed the procedural `penis` shape still being drawn even
  after the overlay reported fully loaded, on both the `penis` structure and
  its `corpora-cavernosa` child. The cause was not tracked down (out of scope
  for this change); this file's own retirement switch does not depend on
  that mechanism working. Worth a closer look separately.
- Proportions come from population means; real anatomy varies at least as
  widely as the ranges Veale et al. report.
- Commissioning a modeller remains the route to scan-grade external anatomy;
  the specification is in `COMMISSIONING_PACKAGES.md`.
