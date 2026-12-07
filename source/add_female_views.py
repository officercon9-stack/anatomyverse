#!/usr/bin/env python3
"""Stage 4: add eight guided 'female anatomy views' to Explore mode > More > Pathway sequences.
Each view is a sequence (existing mechanism, same shape as the CSF, meninges and cord sequences): a list of
steps, each focusing one existing structure with a short text. Additive: three string edits in the LabPage chunk,
nothing existing is removed. Text is draft, written from standard anatomy; pending expert review.
usage: python3 source/add_female_views.py <root> [--write]"""
import glob, re, subprocess, sys, tempfile, os

root = sys.argv[1]
WRITE = "--write" in sys.argv
f = glob.glob(root + "/assets/LabPage-*.js")[0]
s = open(f, encoding="utf-8").read()
DRAFT = "Draft text, pending expert review. "

V = [
    ("female-view-external", "Female view 1: external genital anatomy (vulva)", [
        ("Switch to the female model", "mons-pubis", DRAFT + "Use the female button (♀) first. The mons pubis is the rounded pad of fat over the pubic symphysis. The shapes of the vulva vary a great deal between people; the 3D shapes here are one schematic example, not a standard."),
        ("Labia majora", "labia-majora", "Two rounded folds of skin and fat that run back from the mons pubis and enclose the other external structures."),
        ("Labia minora", "labia-minora", "Thinner folds inside the labia majora that surround the vestibule. At the front they split to form the hood of the clitoris."),
        ("Clitoris", "clitoris", "The visible glans and hood are only the front of the clitoris. See the clitoral view for the deeper parts."),
        ("External urethral opening", "external-urethral-orifice", "The opening of the urethra lies in the vestibule, between the clitoris and the vaginal opening."),
        ("Vaginal opening", "vaginal-opening", "The vaginal opening lies at the back of the vestibule. A thin fold of mucosa, the hymen, may surround or partly cover it. Its appearance varies and it is not a reliable sign of anything."),
    ]),
    ("female-view-clitoris", "Female view 2: the clitoris", [
        ("Glans and hood", "clitoris", DRAFT + "The glans is the small, highly sensitive tip. It is partly covered by the hood (prepuce), which is formed by the upper folds of the labia minora."),
        ("Labia minora and the hood", "labia-minora", "The two upper folds of the labia minora meet over the glans to form the hood."),
        ("Deeper parts", "vaginal-opening", "Beneath the skin the clitoris continues as a body that divides into two crura, which run along the pubic arch. The vestibular bulbs lie on each side of the vaginal opening. These deeper parts are not yet separate 3D structures in the app."),
    ]),
    ("female-view-internal", "Female view 3: internal reproductive organs", [
        ("Vagina", "vagina", DRAFT + "The vagina is a muscular canal between the vestibule and the cervix. It lies between the bladder and urethra in front and the rectum behind. The 3D shape is a simplified drawing."),
        ("Cervix", "cervix", "The narrow lower part of the uterus. It projects into the top of the vagina and has a canal that opens at the external os."),
        ("Uterus", "uterus", "A thick-walled muscular organ between the bladder and the rectum, where a pregnancy develops."),
        ("Uterine tubes", "uterine-tube", "One tube on each side leads from the upper corner of the uterus towards the ovary."),
        ("Ovaries", "ovary", "The ovaries lie on the pelvic side walls. They produce eggs and the hormones oestrogen and progesterone."),
    ]),
    ("female-view-uterus", "Female view 4: uterus and its wall layers", [
        ("The uterus", "uterus", DRAFT + "The uterus has a fundus (top), a body and a lower narrow part, the cervix. The 3D model shows these as one organ."),
        ("Wall layers (text only)", "uterus", "The wall has three layers: the inner endometrium, the thick muscular myometrium and the outer perimetrium. The app does not yet have separate 3D layers or a cavity; they need a licensed model."),
        ("Cervix", "cervix", "The cervix joins the uterus to the vagina. Its canal links the uterine cavity with the vagina."),
    ]),
    ("female-view-tubes-ovaries", "Female view 5: uterine tubes and ovaries", [
        ("Uterine tube", "uterine-tube", DRAFT + "Each tube has four parts: the intramural part in the uterine wall, the narrow isthmus, the wider ampulla and the funnel-shaped infundibulum."),
        ("Fimbriae", "fimbriae-of-uterine-tube", "Finger-like fringes at the end of the infundibulum sweep the egg from the ovary into the tube."),
        ("Ovary", "ovary", "Each ovary contains follicles at different stages. Follicles are not shown separately in the app."),
    ]),
    ("female-view-urinary", "Female view 6: female urinary anatomy", [
        ("Urinary bladder", "urinary-bladder", DRAFT + "The bladder stores urine behind the pubic symphysis, in front of the uterus and vagina."),
        ("Female urethra", "urethra", "In females the urethra is short, about 4 cm, and runs just in front of the vagina."),
        ("External urethral opening", "external-urethral-orifice", "The urethra opens in the vestibule between the clitoris and the vaginal opening."),
    ]),
    ("female-view-pelvic-floor", "Female view 7: pelvic floor and perineum", [
        ("Levator ani and coccygeus", "pelvic-floor-muscles", DRAFT + "These muscles form a supporting sling under the pelvic organs. The urethra, vagina and anal canal pass through it."),
        ("Pubococcygeus", "pubococcygeus-left", "The part of the levator ani that runs back from the pubis beside the urethra, vagina and anal canal."),
        ("Iliococcygeus", "iliococcygeus-left", "A thin sheet that arises from the tendinous arch and slopes to the midline behind the anal canal."),
        ("Coccygeus", "coccygeus-left", "A small muscle on the sacrospinous ligament that completes the pelvic floor at the back."),
        ("Tendinous arch of levator ani", "tendinous-arch-of-levator-ani-left", "The fibrous band on the pelvic side wall from which part of the levator ani arises."),
        ("External anal sphincter", "external-anal-sphincter-left", "The voluntary muscle ring around the anal canal. The perineal body, the perineal muscles and the fascia are not yet in the app."),
    ]),
    ("female-view-midline", "Female view 8: midline order, front to back", [
        ("Bladder", "urinary-bladder", DRAFT + "In a midline (sagittal) view the bladder is at the front. Use Cut section in the Tools tab to look at a section."),
        ("Vagina", "vagina", "Behind the bladder and urethra lies the vagina."),
        ("Uterus", "uterus", "The uterus sits above the vagina, usually tipped forwards over the bladder (its position varies)."),
        ("Rectum", "rectum", "The rectum is at the back, behind the vagina and uterus."),
    ]),
]


def js(t):
    assert "`" not in t and "${" not in t
    return "`" + t + "`"


systems = []
for sid, title, steps in V:
    st = ",".join("{label:%s,structureId:%s,text:%s}" % (js(l), js(i), js(t)) for l, i, t in steps)
    systems.append("{id:%s,name:%s,color:`#ff8fb8`,sequence:{title:%s,illustrative:!0,steps:[%s]}}" % (js(sid), js(title), js(title), st))
DEF = "var _femViews=[" + ",".join(systems) + "];"

A1 = "function ke({onPick:e}){"
A2 = "r=[...h,_csfSys,_cordSys,_menSys].find(e=>e.id===t),i=[...h.filter(e=>e.sequence),_csfSys,_cordSys,_menSys];"
B2 = "r=[...h,_csfSys,_cordSys,_menSys,..._femViews].find(e=>e.id===t),i=[...h.filter(e=>e.sequence),_csfSys,_cordSys,_menSys,..._femViews];"


def ok(c, m):
    print(("PASS  " if c else "FAIL  ") + m)
    if not c:
        sys.exit(1)


ok(s.count(A1) == 1 and s.count(A2) == 1, "both anchors occur exactly once")
ok("_femViews" not in s, "not applied yet")
out = s.replace(A1, DEF + A1, 1).replace(A2, B2, 1)
tmp = tempfile.mktemp(suffix=".mjs")
open(tmp, "w", encoding="utf-8").write(out)
ok(subprocess.run(["node", "--check", tmp], capture_output=True).returncode == 0, "JavaScript syntax check")
os.unlink(tmp)
# every structure id used must be a real record
import json
ids = {i for _, _, st in V for _, i, _ in st}
man = open(glob.glob(root + "/assets/assetManifest-*.js")[0], encoding="utf-8").read()
for i in sorted(ids):
    ok(("{id:`%s`," % i) in man or ('{"id": "%s",' % i) in man, "record exists: %s" % i)
print("views:", len(V), "steps:", sum(len(st) for _, _, st in V))
if WRITE:
    open(f, "w", encoding="utf-8").write(out)
    print("written", f)
else:
    print("dry run")
