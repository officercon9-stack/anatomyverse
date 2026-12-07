#!/usr/bin/env python3
"""Insert nine DRAFT records for the structures the rebuilt female external model adds.

All are reviewStatus `pending-expert-review`. Text is written from standard anatomy;
nothing here is expert-verified. No existing record is touched.

usage: python3 source/add_vulva2_records.py <root> [--write|--off]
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


COMMON = dict(sex="female", system="reproductive", region="pelvis", layer="organs")
ERECT_BLOOD = "Deep and dorsal arteries of the clitoris and the artery of the bulb of the vestibule, branches of the internal pudendal artery."
ERECT_VEIN = "Deep dorsal vein of the clitoris to the vesical venous plexus; superficial dorsal vein to the external pudendal vein."
ERECT_NERVE = "Dorsal nerve of the clitoris (pudendal nerve, S2-S4) for sensation; cavernous nerves from the uterovaginal plexus for erection."

RECORDS = []
RECORDS.append(rec(id="body-of-clitoris", name="Body of the clitoris", latinName="Corpus clitoridis",
    parentId="clitoris", location="Beneath the skin and the mons, running upwards and backwards from the glans towards the pubic symphysis, where it divides into the two crura.",
    description="The shaft of the clitoris: paired corpora cavernosa within a tunica albuginea, joined by a septum. In pooled measurements it averages about 25 mm long and 9 mm wide, so most of the organ lies beneath the surface rather than at the visible glans.",
    function="Erectile tissue. It fills with blood during arousal, which raises and stiffens the glans.",
    bloodSupply=ERECT_BLOOD, venousDrainage=ERECT_VEIN, innervation=ERECT_NERVE, **COMMON))

for side, tag in (("left", "Left"), ("right", "Right")):
    RECORDS.append(rec(id="crus-of-clitoris-%s" % side, name="%s crus of the clitoris" % tag,
        latinName="Crus clitoridis", parentId="clitoris", side=side,
        location="Running backwards and downwards from the body of the clitoris along the inferior surface of the ischiopubic ramus, deep to the ischiocavernosus muscle.",
        description="One of the two tapering limbs of erectile tissue formed where the corpora cavernosa separate. Pooled measurements give a length of about 52 mm, so the crura are far longer than the visible part of the organ.",
        function="Erectile tissue anchoring the clitoris to the pubic arch.",
        bloodSupply=ERECT_BLOOD, venousDrainage=ERECT_VEIN, innervation=ERECT_NERVE, **COMMON))
    RECORDS.append(rec(id="bulb-of-vestibule-%s" % side, name="%s bulb of the vestibule" % tag,
        latinName="Bulbus vestibuli", parentId="vulva", side=side,
        location="Either side of the vaginal opening, deep to the labium minus and the bulbospongiosus muscle, lying on the perineal membrane. Its narrow anterior end joins its fellow and the body of the clitoris; its wider posterior end reaches the greater vestibular gland.",
        description="An elongated mass of erectile tissue, about 52 mm long and 10 mm across at its widest in pooled measurements. The bulbs are a part of the clitoral complex rather than of the vagina.",
        function="Fills with blood during arousal, narrowing the vaginal opening and supporting the vestibule.",
        bloodSupply="Artery of the bulb of the vestibule, a branch of the internal pudendal artery.",
        venousDrainage="Vestibular bulb veins to the internal pudendal vein and the vaginal venous plexus.",
        innervation="Perineal branch of the pudendal nerve (S2-S4); cavernous nerves from the uterovaginal plexus.", **COMMON))
    RECORDS.append(rec(id="greater-vestibular-gland-%s" % side, name="%s greater vestibular gland" % tag,
        latinName="Glandula vestibularis major", parentId="vulva", side=side,
        location="At the posterior end of the bulb of the vestibule, behind and to the side of the vaginal opening; its duct opens into the vestibule between the labium minus and the hymen.",
        description="A pea-sized mucus-secreting gland, the female homologue of the bulbourethral gland. It is not normally palpable unless its duct is blocked.",
        function="Secretes mucus into the vestibule, giving lubrication during arousal.",
        bloodSupply="Branches of the internal pudendal artery.",
        venousDrainage="Internal pudendal vein and the vaginal venous plexus.",
        innervation="Perineal branch of the pudendal nerve (S2-S4) and parasympathetic fibres from S2-S4.", **COMMON))

RECORDS.append(rec(id="vaginal-vestibule", name="Vaginal vestibule", latinName="Vestibulum vaginae",
    parentId="vulva",
    location="The cleft between the labia minora, running from the clitoris in front to the posterior commissure behind.",
    description="The surface into which the urethra and the vagina open, together with the ducts of the greater and lesser vestibular glands. Its border with the labium minus is Hart's line.",
    function="Receives the urethral and vaginal openings and the vestibular gland ducts.",
    bloodSupply="Branches of the internal pudendal artery.",
    venousDrainage="Internal pudendal vein and the vaginal venous plexus.",
    innervation="Perineal branch of the pudendal nerve (S2-S4), with the posterior labial nerves.", **COMMON))

RECORDS.append(rec(id="perineal-body", name="Perineal body", latinName="Corpus perineale",
    parentId="vulva", region="perineum", layer="organs", sex="female", system="reproductive",
    location="In the midline between the posterior wall of the vaginal vestibule and the anal canal, at the centre of the perineum.",
    description="A fibromuscular node where the bulbospongiosus, the superficial and deep transverse perineal muscles, the external anal sphincter and fibres of the levator ani meet.",
    function="A central anchor for the perineal muscles and an important support of the pelvic floor. Tearing of it during childbirth is associated with prolapse and with faecal incontinence.",
    bloodSupply="Perineal branches of the internal pudendal artery.",
    venousDrainage="Internal pudendal vein.",
    innervation="Perineal branch of the pudendal nerve (S2-S4)."))

BLOCK = ",".join(RECORDS)
ANCHOR = "{id:`clitoris`,"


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
