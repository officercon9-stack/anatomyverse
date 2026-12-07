#!/usr/bin/env python3
"""Writes source/stage4_pelvic_records.json: 12 DRAFT records (all pending-expert-review) for the Z-Anatomy
pelvic floor parts added in Stage 4. Text is written from standard anatomy; nothing is expert-verified."""
import json

OPX = {"sourceId": "openstax-ap2e", "locator": "Chapter 11: The Muscular System"}
TA2 = lambda loc: {"sourceId": "fipat-ta2", "locator": loc}

BASE = {
    "pubococcygeus": dict(
        name="pubococcygeus", latin="Musculus pubococcygeus", syn=["PC muscle", "part of levator ani"],
        parent="pelvic-floor-muscles", system="muscular", layer="muscles",
        location="The medial, anterior part of the levator ani. It runs backwards from the pubis on each side of the midline, beside the urethra, vagina (or prostate) and anal canal.",
        description="A thin, band-like part of the levator ani. Its fibres pass backwards from the pubic bone and tendinous arch, blend with the walls of the urethra, vagina or prostate, the perineal body and the anal canal, and reach the anococcygeal raphe and coccyx.",
        function="Supports the pelvic organs, helps keep the pelvic floor closed, and takes part in urinary and faecal continence. Its fibres around the vagina or prostate are sometimes named pubovaginalis and puboprostaticus.",
        origin="Posterior surface of the body of the pubis and the anterior part of the tendinous arch of levator ani.",
        insertion="Anococcygeal raphe and coccyx, with fibres into the perineal body and the walls of the urethra, vagina or prostate and anal canal.",
        innervation="Nerve to levator ani (S3-S4) from the sacral plexus on its upper surface, and branches of the pudendal nerve on its lower surface.",
        blood="Inferior gluteal, internal pudendal and inferior vesical (or vaginal) arteries.",
        clinical="Stretching or tearing of the levator ani in childbirth is linked to pelvic organ prolapse and stress urinary incontinence.",
        landmarks=["Pubic bone", "Tendinous arch of levator ani", "Perineal body", "Anococcygeal raphe", "Coccyx"],
        objectives=["Name the three main parts of the levator ani and the bones and arch they come from.", "Explain how the pubococcygeus supports the urethra, vagina or prostate and anal canal."],
        loc_ta="Musculus pubococcygeus"),
    "iliococcygeus": dict(
        name="iliococcygeus", latin="Musculus iliococcygeus", syn=["part of levator ani"],
        parent="pelvic-floor-muscles", system="muscular", layer="muscles",
        location="The lateral, posterior part of the levator ani, forming a thin horizontal sheet that slopes down from the pelvic side wall to the midline behind the anal canal.",
        description="A thin sheet of muscle that arises from the tendinous arch of levator ani and the ischial spine and runs to the anococcygeal raphe and the coccyx. It forms the posterior and lateral part of the pelvic diaphragm.",
        function="Holds up the pelvic organs and forms a supporting hammock behind the rectum together with the other parts of the levator ani.",
        origin="Posterior part of the tendinous arch of levator ani and the ischial spine.",
        insertion="Anococcygeal raphe and the lower part of the coccyx.",
        innervation="Nerve to levator ani (S3-S4) and branches of the pudendal nerve.",
        blood="Inferior gluteal and internal pudendal arteries.",
        clinical="It is often thin and may be torn or stretched in childbirth or weakened with age, contributing to pelvic floor weakness.",
        landmarks=["Tendinous arch of levator ani", "Ischial spine", "Anococcygeal raphe", "Coccyx"],
        objectives=["Describe the origin and insertion of iliococcygeus.", "Say which part of the pelvic diaphragm lies behind the anal canal."],
        loc_ta="Musculus iliococcygeus"),
    "coccygeus": dict(
        name="coccygeus", latin="Musculus coccygeus (ischiococcygeus)", syn=["ischiococcygeus"],
        parent="pelvic-floor-muscles", system="muscular", layer="muscles",
        location="Behind the levator ani at the back of the pelvic floor, lying on the sacrospinous ligament between the ischial spine and the sides of the lower sacrum and coccyx.",
        description="A small triangular muscle with tendinous fibres on the sacrospinous ligament. It completes the pelvic diaphragm behind the levator ani.",
        function="Supports the pelvic floor, and pulls the coccyx forward after it has been pushed back, for example in defecation and childbirth.",
        origin="Ischial spine and the pelvic surface of the sacrospinous ligament.",
        insertion="Lateral margin of the coccyx and the lowest part of the sacrum.",
        innervation="Branches of the anterior rami of S3-S4 (nerve to coccygeus).",
        blood="Inferior gluteal and lateral sacral arteries.",
        clinical="Pain around the coccyx (coccydynia) may involve the coccygeus and the nearby pelvic floor muscles.",
        landmarks=["Ischial spine", "Sacrospinous ligament", "Coccyx", "Sacrum"],
        objectives=["State the origin and insertion of coccygeus.", "Explain how it differs from the levator ani."],
        loc_ta="Musculus coccygeus"),
    "puboanalis": dict(
        name="puboanalis", latin="Musculus puboanalis", syn=["pubo-analis muscle"],
        parent="pelvic-floor-muscles", system="muscular", layer="muscles",
        location="Beside the anal canal, running from the pubis backwards to the wall of the anal canal.",
        description="The part of the levator ani whose fibres end in the wall of the anal canal. In the Terminologia Anatomica it is listed under the pubococcygeus. Z-Anatomy models it as a separate muscle, so it is shown separately here.",
        function="Helps close the anal canal and supports the pelvic floor.",
        origin="Posterior surface of the pubis.",
        insertion="Wall of the anal canal, between the internal and external anal sphincters.",
        innervation="Nerve to levator ani (S3-S4) and branches of the pudendal nerve.",
        blood="Inferior gluteal and internal pudendal arteries.",
        clinical="Its fibres contribute to anal continence; injury to the levator ani and anal sphincters at childbirth can reduce continence.",
        landmarks=["Pubic bone", "Anal canal", "External anal sphincter"],
        objectives=["Say where the puboanalis ends.", "Explain why this part of the levator ani matters for faecal continence."],
        loc_ta="Musculus puboanalis"),
    "tendinous-arch-of-levator-ani": dict(
        name="tendinous arch of levator ani", latin="Arcus tendineus musculi levatoris ani", syn=["white line of the pelvis (part)"],
        parent="pelvic-floor-muscles", system="skeletal", layer="bones",
        location="A thickened band in the fascia covering the obturator internus on the pelvic side wall, from near the back of the pubic body to the ischial spine.",
        description="A fibrous band in the obturator internus fascia from which the iliococcygeus and part of the pubococcygeus arise.",
        function="Gives the levator ani a line of origin on the pelvic side wall, so the muscle can span the pelvis without arising from bone.",
        origin="Posterior part of the pubic body near the pubic symphysis.",
        insertion="Ischial spine.",
        innervation="Not applicable; a fibrous band.",
        blood="Supplied by branches of the internal pudendal and obturator arteries.",
        clinical="Its main importance is as the line of origin of the levator ani, so damage to the levator ani can involve its attachment here.",
        landmarks=["Pubic symphysis", "Ischial spine", "Obturator internus"],
        objectives=["Say what the tendinous arch of levator ani is and which muscle parts arise from it."],
        loc_ta="Arcus tendineus musculi levatoris ani"),
    "external-anal-sphincter": dict(
        name="external anal sphincter", latin="Musculus sphincter ani externus", syn=["anal sphincter, external"],
        parent=None, system="muscular", layer="muscles",
        location="A ring of striated muscle around the lower anal canal, outside the internal anal sphincter, at the anal verge.",
        description="A voluntary striated muscle ring around the anal canal, described with subcutaneous, superficial and deep parts. Z-Anatomy models it as left and right halves, so it is shown as two parts.",
        function="Closes the anal canal voluntarily and maintains faecal continence, especially when the rectum fills.",
        origin="Anococcygeal ligament and the coccyx (back); perineal body (front).",
        insertion="Forms a ring around the anal canal.",
        innervation="Inferior rectal nerve (branch of the pudendal nerve, S2-S4) and the perineal branch of S4.",
        blood="Inferior rectal artery (internal pudendal).",
        clinical="Tears of the external anal sphincter at childbirth (obstetric anal sphincter injury) can cause faecal incontinence if not repaired.",
        landmarks=["Anal canal", "Perineal body", "Anococcygeal ligament", "Levator ani"],
        objectives=["Name the nerve supply of the external anal sphincter.", "Contrast it with the internal anal sphincter."],
        loc_ta="Musculus sphincter ani externus"),
}

recs = []
for key, b in BASE.items():
    for side in ("left", "right"):
        rid = "%s-%s" % (key, side)
        cap = b["name"][0].upper() + b["name"][1:]
        r = {
            "id": rid,
            "name": "%s %s" % (side.capitalize(), b["name"]),
            "latinName": b["latin"],
            "synonyms": b["syn"],
            "system": b["system"],
            "region": "pelvis",
            "layer": b["layer"],
            "side": side,
            "location": b["location"],
            "description": b["description"],
            "function": b["function"],
            "origin": b["origin"],
            "insertion": b["insertion"],
            "innervation": b["innervation"],
            "bloodSupply": b["blood"],
            "clinicalRelevance": b["clinical"],
            "landmarks": b["landmarks"],
            "learningObjectives": b["objectives"],
            "sources": [TA2(b["loc_ta"]), OPX],
            "reviewStatus": "pending-expert-review",
        }
        if b["parent"]:
            # Stage 5: parent is the existing side record (pelvic-floor-muscles-left/right) so that the legacy ids
            # still expand to the new meshes after the old aggregate mesh is retired from the default scene.
            r["parentId"] = "%s-%s" % (b["parent"], side)
        recs.append(r)

out = {"_note": "DRAFT. All pending-expert-review; text written from standard anatomy; nothing is expert-verified. 3D shapes are Z-Anatomy (CC BY-SA 4.0), fitted to the app pelvis.", "records": recs}
json.dump(out, open("source/stage4_pelvic_records.json", "w"), indent=1, ensure_ascii=False)
print(len(recs), "records")
