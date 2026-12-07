#!/usr/bin/env python3
"""Stage 4: add 'Female anatomy views' (8 buttons) to the existing Animate menu in the 3D viewer, so they work on phones.
A view = switch to the female model, isolate the listed structures, frame them from a standard direction.
Additive: one helper block before `function _AnimateMenu` and one group of buttons inside the menu; nothing is removed.
Rollback: python3 source/add_female_view_buttons.py <root> --remove   (restores the original text exactly)
usage: python3 source/add_female_view_buttons.py <root> [--write|--remove]"""
import glob, subprocess, sys, tempfile, os

root = sys.argv[1]
MODE = "write" if "--write" in sys.argv else ("remove" if "--remove" in sys.argv else "dry")
f = glob.glob(root + "/assets/AnatomyViewer-*.js")[0]
s = open(f, encoding="utf-8").read()

VIEWS = [
    ("1", "1. External genital anatomy (vulva)", "Mons pubis, labia, clitoris, openings. Schematic shapes.", ["mons-pubis", "labia-majora", "labia-minora", "clitoris", "vaginal-opening", "external-urethral-orifice"], "anterior"),
    ("2", "2. Clitoris", "Glans and hood only; deeper parts not yet modelled.", ["clitoris", "labia-minora"], "anterior"),
    ("3", "3. Internal reproductive organs", "Vagina, cervix, uterus, tubes, ovaries.", ["vagina", "cervix", "uterus", "uterine-tube", "fimbriae-of-uterine-tube", "ovary"], "anterior"),
    ("4", "4. Uterus and cervix", "Wall layers and cavity are not yet modelled.", ["uterus", "cervix"], "anterior"),
    ("5", "5. Uterine tubes and ovaries", "Follicles are not shown separately.", ["uterus", "uterine-tube", "fimbriae-of-uterine-tube", "ovary"], "anterior"),
    ("6", "6. Female urinary anatomy", "Bladder, urethra and its opening.", ["urinary-bladder", "urethra", "external-urethral-orifice"], "left"),
    ("7", "7. Pelvic floor and perineum", "Levator ani parts, coccygeus, anal sphincter.", ["pubococcygeus-left", "pubococcygeus-right", "iliococcygeus-left", "iliococcygeus-right", "coccygeus-left", "coccygeus-right", "puboanalis-left", "puboanalis-right", "tendinous-arch-of-levator-ani-left", "tendinous-arch-of-levator-ani-right", "external-anal-sphincter-left", "external-anal-sphincter-right", "rectum"], "superior"),
    ("8", "8. Midline order (sagittal)", "Bladder, urethra, vagina, uterus, rectum from the side.", ["urinary-bladder", "urethra", "vagina", "cervix", "uterus", "rectum"], "left"),
]


def js(t):
    assert "`" not in t and "${" not in t and "\\" not in t
    return "`" + t + "`"


defs = "var _femViewDefs=[" + ",".join(
    "{id:%s,title:%s,note:%s,ids:[%s],view:%s}" % (js("fv" + i), js(t), js(n), ",".join(js(x) for x in ids), js(v))
    for i, t, n, ids, v in VIEWS
) + "];"
run = ("function _femRun(v){let s=D.getState();s.setSex(`female`);setTimeout(()=>{let t=D.getState();t.focusStructure(v.ids[0],{reveal:!0});"
       "t.isolate(v.ids);D.setState({xray:!1,selectedId:null,cameraRequest:{seq:(D.getState().cameraRequest?.seq||0)+1,focusIds:v.ids,view:v.view}})},"
       "s.sex===`female`?150:1300)}")
HELPER = "/*s4-female-views*/" + defs + run + "/*end-s4*/"
GROUP = ("/*s4g*/,(0,A.jsxs)(`div`,{className:`mt-1 flex flex-col gap-2 border-t pt-2`,style:{borderColor:`var(--av-border)`},children:["
         "(0,A.jsxs)(`p`,{className:`text-[11px] text-[var(--av-text-muted)]`,children:[`Female anatomy views (draft, pending expert review). Each view isolates its structures; use Show all in the View tab to restore.`]}),"
         "..._femViewDefs.map(_v=>(0,A.jsx)(`button`,{type:`button`,className:`av-option`,\"data-femview\":_v.id,onClick:()=>{_femRun(_v);_setSm(!1)},"
         "children:(0,A.jsxs)(`span`,{className:`flex-1 text-left`,children:[(0,A.jsx)(`span`,{className:`block font-medium text-[var(--av-text)]`,children:_v.title}),"
         "(0,A.jsx)(`span`,{className:`block text-[11px] text-[var(--av-text-muted)]`,children:_v.note})]})},_v.id))]})/*end-s4g*/")

A_FN = "function _AnimateMenu(){"
# insertion point for the group: just before the first 'Coming soon' item (Digestive - Peristalsis)
A_GRP = ",(0,A.jsxs)(`div`,{className:`av-option opacity-50`,children:[(0,A.jsxs)(`span`,{className:`flex-1 text-left`,children:[(0,A.jsx)(`span`,{className:`block font-medium text-[var(--av-text)]`,children:`\\u{1F37D}"


def ok(c, m):
    print(("PASS  " if c else "FAIL  ") + m)
    if not c:
        sys.exit(1)


if MODE == "remove":
    ok("/*s4-female-views*/" in s, "present")
    a = s.index("/*s4-female-views*/")
    b = s.index("/*end-s4*/") + len("/*end-s4*/")
    s2 = s[:a] + s[b:]
    a = s2.index("/*s4g*/")
    b = s2.index("/*end-s4g*/") + len("/*end-s4g*/")
    s2 = s2[:a] + s2[b:]
    open(f, "w", encoding="utf-8").write(s2)
    print("removed")
    sys.exit(0)

ok("/*s4-female-views*/" not in s, "not applied yet")
ok(s.count(A_FN) == 1, "helper anchor occurs once")
ok(s.count(A_GRP) == 1, "menu anchor occurs once")
out = s.replace(A_FN, HELPER + A_FN, 1).replace(A_GRP, GROUP + A_GRP, 1)
tmp = tempfile.mktemp(suffix=".mjs")
open(tmp, "w", encoding="utf-8").write(out)
ok(subprocess.run(["node", "--check", tmp], capture_output=True).returncode == 0, "JavaScript syntax check")
os.unlink(tmp)
man = open(glob.glob(root + "/assets/assetManifest-*.js")[0], encoding="utf-8").read()
for i in sorted({x for _, _, _, ids, _ in VIEWS for x in ids}):
    ok(("{id:`%s`," % i) in man or ('{"id": "%s",' % i) in man, "record exists: %s" % i)
if MODE == "write":
    open(f, "w", encoding="utf-8").write(out)
    print("written", f)
else:
    print("dry run")
