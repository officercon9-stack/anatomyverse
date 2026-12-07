# Female external genital structures — what the model is built from

The seven external structures in this app were primitives written in code:
two bent ellipsoids for the labia majora, a tube for the labia minora, a blob
with a hood for the clitoris. The clitoral body, both crura and both bulbs of
the vestibule were not modelled at all, so roughly a tenth of the organ was on
screen.

`source/build_female_external.py` replaces them. Every structure is a surface
swept along an anatomical path, and every dimension below traces to a
published measurement. Placement uses landmarks measured out of this app's own
female pelvis, so the structures sit on the pubic arch and around the vestibule
where they belong.

**This is still a schematic model, not scan-derived data.** No licensed
scan-derived mesh of these structures exists in HuBMAP, Z-Anatomy or
BodyParts3D — established by listing every file in every release. The new
records are `pending-expert-review` and stay that way until a named anatomist
signs them off.

## Measurements used

| Structure | Built to | Source |
|---|---|---|
| Clitoral glans | 6.40 mm long, 5.14 mm wide | Longhurst et al. 2024, *Clinical Anatomy*, meta-analysis of 21 studies |
| Clitoral body | 25.46 mm long, 9.00 mm wide | same |
| Crus of the clitoris | 52.41 mm long, 8.71 mm wide at origin | same |
| Bulb of the vestibule | 52.00 mm long, 10.33 mm at widest | same |
| Prepuce | 23.19 mm | same |
| Labia minora | 55 mm long, 21 mm wide | Lloyd et al. 2005, *BJOG*, 50 premenopausal women: length 20–100 mm, width 7–50 mm |
| Labia majora | 62 mm, fitted to this model's pelvis | within the range commonly reported |
| Greater vestibular gland | about 4 mm | pea-sized, standard description |

A cadaveric series (Ginger et al. 2019, *AJOG*, 27 cadavers) gives a median
clitoral body of 29 mm × 9 mm, glans 8 mm × 4 mm and crura 50 mm (range
25–68 mm), which brackets the pooled figures used here.

## What was added that the app did not have

`body-of-clitoris`, `crus-of-clitoris-left`, `crus-of-clitoris-right`,
`bulb-of-vestibule-left`, `bulb-of-vestibule-right`,
`greater-vestibular-gland-left`, `greater-vestibular-gland-right`,
`vaginal-vestibule`, `perineal-body`.

## What is kept and what is retired

The new asset is `anatomyverse-vulva2`. The older `anatomyverse-vulva` keeps
its mons pubis; its labia majora, labia minora and clitoris meshes are hidden
by a filter in the viewer. They are not deleted: setting
`localStorage['av.legacyVulva'] = '1'` brings them back, the same fallback used
for the retired levator ani.

## Rolling it back

```
python3 source/add_vulva2_asset.py   . --off    # unregister and un-retire
python3 source/add_vulva2_records.py . --off    # remove the nine draft records
```

## Known limits

- Surface quality is bounded by what a swept surface can do. The bulbs in
  particular read as segmented where their cross-section changes quickly.
- There is no continuous vulvar skin surface tying the labia and mons into one
  form, so in an isolated view the structures read as separate parts.
- Proportions come from population means. Real anatomy varies widely, as the
  Lloyd ranges show, and one mean shape cannot represent that.
- Commissioning a modeller remains the route to scan-grade external anatomy;
  the specification is in `COMMISSIONING_PACKAGES.md`.
