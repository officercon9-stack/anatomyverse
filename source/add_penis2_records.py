#!/usr/bin/env python3
"""Insert four DRAFT records for the root structures the rebuilt male external
model adds (crura, bulb of the penis, bulbourethral glands). All are
reviewStatus `pending-expert-review`. Text is written from standard anatomy;
nothing here is expert-verified. No existing record is touched.

usage: python3 source/add_penis2_records.py <root> [--write|--off]
"""
import glob, re, sys

root = sys.argv[1]
WRITE = "--write" in sys.argv
OFF = "--off" in sys.argv
F = glob.glob(root + "/assets/assetManifest-*.js")[0]
s = open(F, encoding="utf-8").read()

SRC = "sources:[...y(v.reproductive)]"


def rec(**k):
    order = ["id", "bloodSupply", "venousDrainage", "innervation", "sex", "name", "latinName",
             "system", "region", "layer", "parentId", "side", "location", "description", "function"]
    parts = []
    for f in order:
        if f in k and k[f] is not None:
            parts.append("%s:`%s`" % (f, k[f].replace("`", "'")))
    parts.append(SRC)
    parts.append("reviewStatus:`pending-expert-review`")
    return "{" + ",".join(parts) + "}"


COMMON = dict(sex="male", system="reproductive", region="pelvis", layer="organs", parentId="penis")
ERECT_BLOOD = "Deep artery of the penis and the artery of the bulb of the penis, branches of the internal pudendal artery."
ERECT_VEIN = "Deep dorsal vein of the penis to the prostatic plexus; cavernous veins."
ERECT_NERVE = "Dorsal nerve of the penis (pudendal nerve, S2-S4) for sensation; cavernous nerves from the prostatic plexus for erection."

RECORDS = []

for side, tag in (("left", "Left"), ("right", "Right")):
    RECORDS.append(rec(id="crus-of-penis-%s" % side, name="%s crus of the penis" % tag,
        latinName="Crus penis", side=side,
        location="Running backwards from where the corpora cavernosa separate, along the inferior surface of the ischiopubic ramus, deep to the ischiocavernosus muscle, to a firm attachment near the ischial tuberosity.",
        description="One of the two tapering limbs of erectile tissue formed where the corpora cavernosa diverge at the root. Not covered by a dedicated morphometric study the way the shaft and glans are; modelled here at roughly half the organ's total length, in line with the standard description of the root as a third to a half of the penis.",
        function="Erectile tissue anchoring the penis to the pubic arch; keeps the organ from being pushed into the perineum during intercourse.",
        bloodSupply=ERECT_BLOOD, venousDrainage=ERECT_VEIN, innervation=ERECT_NERVE, **COMMON))

RECORDS.append(rec(id="bulb-of-penis", name="Bulb of the penis", latinName="Bulbus penis",
    location="A single midline mass between the two crura, on the perineal membrane, covered by the bulbospongiosus muscle; continues forward as the corpus spongiosum.",
    description="The expanded, posterior end of the corpus spongiosum. The urethra enters its upper surface. Proportioned here at roughly a third of the organ's total length, matching the standard description of the root; not from a dedicated morphometric study.",
    function="Erectile tissue; the bulbospongiosus muscle compresses it to help empty the urethra after urination and during ejaculation.",
    bloodSupply="Artery of the bulb of the penis, a branch of the internal pudendal artery.",
    venousDrainage="Bulbar veins to the internal pudendal vein and the prostatic venous plexus.",
    innervation="Perineal branch of the pudendal nerve (S2-S4); cavernous nerves from the prostatic plexus.", **COMMON))

for side, tag in (("left", "Left"), ("right", "Right")):
    RECORDS.append(rec(id="bulbourethral-gland-%s" % side, name="%s bulbourethral gland" % tag,
        latinName="Glandula bulbourethralis", side=side,
        location="Within the urogenital diaphragm, posterolateral to the membranous urethra, close to the bulb of the penis; its duct runs forward to open into the proximal spongy urethra.",
        description="A pea-sized gland, also known as Cowper's gland - the male homologue of the greater vestibular gland.",
        function="Secretes a clear, mucus-rich fluid before ejaculation that lubricates the urethra and neutralises residual acidity from urine.",
        bloodSupply="Artery of the bulb of the penis.",
        venousDrainage="Internal pudendal vein and the prostatic venous plexus.",
        innervation="Perineal branch of the pudendal nerve (S2-S4); parasympathetic fibres from the prostatic plexus.", **COMMON))

BLOCK = ",".join(RECORDS)
ANCHOR = "{id:`scrotum`,"


def ok(c, m):
    print(("PASS  " if c else "FAIL  ") + m)
    if not c:
        sys.exit(1)


if OFF:
    out = s.replace(BLOCK + ",", "").replace("," + BLOCK, "")
    ok(out != s, "records found and removed")
else:
    ok(s.count(ANCHOR) == 1, "anchor record occurs once")
    for r in RECORDS:
        rid = re.search(r"id:`([^`]+)`", r).group(1)
        ok(("id:`%s`" % rid) not in s, "record %s does not exist yet" % rid)
    out = s.replace(ANCHOR, BLOCK + "," + ANCHOR, 1)

print("%d records, %+d bytes" % (len(RECORDS), len(out) - len(s)))
if WRITE or OFF:
    open(F, "w", encoding="utf-8").write(out)
    print("written")
else:
    print("dry run only; pass --write to apply")
