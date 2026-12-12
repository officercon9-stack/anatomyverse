# Dissection content: female pelvic organs. Written from standard anatomy texts; pending expert review.
from content_kidney_heart import P

UT_A = 'Uterine artery (internal iliac), joining the ovarian artery at the cornu'
UT_V = 'Uterine venous plexus → internal iliac veins'
UT_N = 'Uterovaginal plexus: sympathetic T10–L1 (pain from the body of the uterus); parasympathetic S2–S4 (pain from the cervix)'
OV_A = 'Ovarian artery (aorta, L2) in the suspensory ligament, joined by the uterine artery'
OV_V = 'Ovarian vein: right to the inferior vena cava, left to the left renal vein'
UTERUS = ['fundus-of-uterus', 'body-of-uterus', 'cornua', 'lower-uterine-segment', 'cervix', 'internal-os', 'external-os', 'endometrium']
TUBE = ['intramural-tube', 'isthmus-of-tube', 'ampulla-of-tube', 'infundibulum', 'fimbriae']
LIG = ['broad-ligament', 'round-ligaments', 'cardinal-ligaments', 'uterosacral-ligaments', 'ovarian-ligaments', 'suspensory-ligaments', 'uterovesical-pouch']
UR = ['bladder', 'trigone', 'female-urethra', 'external-urethral-sphincter', 'ureters']

FEMALE = {
 'name': 'Female pelvic organs', 'short': 'Female repro', 'icon': '♀', 'model': 'organs/female-reproductive.glb?v=1',
 'tagline': 'Uterus, tubes, ovaries, vagina, ligaments, bladder and urethra',
 'frame': UTERUS + ['vagina', 'ovaries', 'ampulla-of-tube', 'bladder'],
 'hidden': ['uterovesical-pouch'],
 'explode': True,
 'magnify': [{'organ': 'ovary-section', 'label': 'Magnify: ovary (follicles, corpus luteum)'}],
 'planes': [
  {'id': 'midsagittal', 'name': 'Midsagittal', 'type': 'axis', 'normal': [1, 0, 0], 'through': 'cervix', 'toward': [1, 0, 0], 'up': [0, 1, 0]},
  {'id': 'coronal', 'name': 'Coronal (uterus)', 'type': 'axis-points', 'points': ['cervix', 'fundus-of-uterus'], 'contains': [1, 0, 0], 'toward': [0, -0.3, -1], 'up': [0, 1, 0]},
 ],
 'steps': [
  {'name': 'Uterus with adnexa', 'text': 'From behind: the uterus (fundus, body, cervix) with the uterine tubes running out to the ovaries. Each tube has an intramural part, isthmus, ampulla and funnel-shaped infundibulum fringed by fimbriae.', 'cut': False, 'hide': ['bladder', 'trigone', 'female-urethra', 'external-urethral-sphincter', 'broad-ligament', 'cardinal-ligaments', 'uterosacral-ligaments', 'round-ligaments'], 'view': {'dir': [0, 0.25, -1], 'up': [0, 1, 0]}},
  {'name': 'Pelvic organs from the front', 'text': 'The bladder lies in front of and below the uterus, which normally tilts forwards over it (anteverted and anteflexed). The vagina runs down and forwards from the cervix.', 'cut': False, 'view': {'dir': [0.25, 0.15, 1], 'up': [0, 1, 0]}},
  {'name': 'Supporting ligaments', 'text': 'The broad ligament drapes over the uterus and tubes. The round ligaments run forward to the inguinal canals; the cardinal (transverse cervical) and uterosacral ligaments hold the cervix and upper vagina, the main support against prolapse.', 'cut': False, 'show': ['uterovesical-pouch'], 'view': {'dir': [0.4, 0.5, -0.8], 'up': [0, 1, 0]}},
  {'name': 'Blood supply', 'text': 'Each uterine artery runs across the cardinal ligament and passes over the ureter about 2 cm from the cervix ("water under the bridge"), where the ureter can be injured at hysterectomy; it joins the ovarian artery near the cornu.', 'cut': False, 'ghost': ['broad-ligament', 'cardinal-ligaments', 'bladder'], 'focus': ['uterine-arteries', 'uterine-veins', 'cervix', 'body-of-uterus'], 'view': {'dir': [0.6, 0.35, 0.75], 'up': [0, 1, 0]}},
  {'name': 'Midsagittal section', 'text': 'Bladder in front, uterus above it, vagina behind and below: the cervix projects into the top of the vagina, surrounded by the fornices. The uterine cavity is a narrow slit continuous with the cervical canal.', 'cut': True, 'plane': 0, 'hide': ['broad-ligament', 'cardinal-ligaments', 'uterosacral-ligaments']},
  {'name': 'Uterus in coronal section', 'text': 'Viewed from behind: the thick myometrium, the endometrium lining a triangular cavity that opens into the tubes at the cornua, and the cervical canal between the internal and external os.', 'cut': True, 'plane': 1, 'hide': LIG + UR + ['ovaries'] + TUBE[1:], 'focus': UTERUS},
 ],
 'groups': [{'name': 'Uterus', 'parts': UTERUS}, {'name': 'Uterine tubes and ovaries', 'parts': TUBE + ['ovaries']}, {'name': 'Vagina', 'parts': ['vagina', 'vaginal-fornices']}, {'name': 'Ligaments', 'parts': LIG}, {'name': 'Urinary', 'parts': UR}, {'name': 'Vessels', 'parts': ['uterine-arteries', 'uterine-veins']}],
 'vesselParts': ['uterine-arteries', 'uterine-veins', 'ureters'],
 'parts': {
  'fundus-of-uterus': P('Fundus of uterus', 'Rounded top of the uterus above the openings of the tubes.', UT_A + '; ovarian branches', UT_V, UT_N, 'Para-aortic nodes (with the ovarian vessels) and superficial inguinal nodes (along the round ligament)', 3, 'Fundus'),
  'body-of-uterus': P('Body of uterus', 'Main part of the uterus, about 5 cm long; wall of perimetrium (serosa), thick myometrium (smooth muscle) and endometrium.', UT_A, UT_V, UT_N, 'External iliac nodes', 3, 'Body'),
  'cornua': P('Cornua', 'Upper corners where the uterine tubes join and the round and ovarian ligaments attach.', 'Uterine and ovarian arteries meet here', None, None, None, 2, 'Cornu'),
  'lower-uterine-segment': P('Lower uterine segment (isthmus)', 'Narrow part between body and cervix; in pregnancy it thins and is where a caesarean incision is usually made.', UT_A, UT_V, UT_N, None, 2, 'Lower segment'),
  'cervix': P('Cervix', 'Lowest part (about 2.5 cm), partly projecting into the vagina. The transformation zone round the external os is where cervical cancer begins and is sampled in screening.', 'Uterine artery (cervical branches)', UT_V, 'Parasympathetic S2–S4 (pelvic splanchnic)', 'Internal and external iliac and sacral nodes', 3),
  'internal-os': P('Internal os', 'Upper opening of the cervical canal into the uterine cavity.', None, None, None, None, 1),
  'external-os': P('External os', 'Opening of the cervix into the vagina: round before childbirth, slit-like after.', None, None, None, None, 2),
  'endometrium': P('Endometrium (drawn)', 'Lining of the uterine cavity: a functional layer that thickens and is shed at menstruation, over a basal layer that regrows it. Drawn by 3D Anatomy on the cavity surface of the source model.', 'Spiral and straight arteries from the uterine artery', None, None, None, 2),
  'vagina': P('Vagina', 'Fibromuscular tube 7–9 cm long: mucosa (non-keratinised stratified squamous with rugae), muscle layer and adventitia.', 'Vaginal and uterine arteries, internal pudendal below', 'Vaginal venous plexus', 'Upper part: uterovaginal plexus; lowest part: pudendal nerve (sensitive)', 'Upper: internal and external iliac; lower: superficial inguinal nodes', 3),
  'vaginal-fornices': P('Vaginal fornices', 'Recesses round the cervix; the posterior fornix is deepest and lies just in front of the rectouterine pouch (of Douglas).', None, None, None, None, 2, 'Fornices'),
  'ovaries': P('Ovaries', 'Almond-shaped (about 3 × 1.5 × 1 cm) in the ovarian fossa on the side wall of the pelvis: cortex with follicles, medulla with vessels (see the magnified view).', OV_A, OV_V, 'Ovarian plexus (T10–T11); pain felt round the umbilicus', 'Para-aortic nodes', 3, 'Ovary'),
  'intramural-tube': P('Intramural part of the tube', 'Part of each tube passing through the uterine wall to the cavity.', None, None, None, None, 1, 'Intramural part'),
  'isthmus-of-tube': P('Isthmus of the uterine tube', 'Narrow inner third; the part tied or cut in sterilisation.', UT_A, None, None, None, 2, 'Isthmus'),
  'ampulla-of-tube': P('Ampulla of the uterine tube', 'Widest, longest part, where fertilisation usually happens and ectopic pregnancies most often implant.', 'Uterine and ovarian arteries', None, None, 'Para-aortic nodes', 3, 'Ampulla'),
  'infundibulum': P('Infundibulum', 'Funnel at the outer end opening into the peritoneal cavity (abdominal ostium).', None, None, None, None, 2),
  'fimbriae': P('Fimbriae', 'Finger-like fringes that sweep over the ovary to catch the oocyte at ovulation.', None, None, None, None, 2),
  'bladder': P('Urinary bladder', 'In front of the uterus and upper vagina.', 'Superior and inferior vesical (vaginal) arteries', 'Vesical plexus', None, None, 2),
  'trigone': P('Trigone', 'Smooth triangle between the ureteric orifices and the urethral opening; lies on the anterior vaginal wall.', None, None, None, None, 1),
  'female-urethra': P('Female urethra (drawn)', 'About 4 cm (here about 3.4 cm) from the bladder neck to the external orifice in the vestibule, in front of the vaginal opening and along the anterior vaginal wall. Its shortness makes urinary infection commoner in women. Drawn by 3D Anatomy (not in the source model).', 'Internal pudendal and vaginal arteries', None, 'Pudendal nerve (sphincter)', 'Internal iliac and sacral nodes', 3, 'Urethra'),
  'external-urethral-sphincter': P('External urethral sphincter (drawn)', 'Voluntary muscle round the middle of the urethra, with the compressor urethrae and urethrovaginal sphincter. Drawn by 3D Anatomy.', None, None, 'Pudendal nerve', None, 2, 'External sphincter'),
  'ureters': P('Ureters', 'Run down the side wall of the pelvis and pass under the uterine arteries to the bladder.', None, None, None, None, 2),
  'broad-ligament': P('Broad ligament', 'Double fold of peritoneum from the sides of the uterus to the pelvic walls; its parts are the mesometrium, mesosalpinx (round the tube) and mesovarium (holding the ovary).', None, None, None, None, 2),
  'round-ligaments': P('Round ligaments of the uterus', 'From the cornua through the inguinal canals to the labia majora; remnants of the gubernaculum that help keep the uterus tilted forwards.', 'Artery of the round ligament', None, None, 'Superficial inguinal nodes', 2, 'Round ligament'),
  'cardinal-ligaments': P('Cardinal (transverse cervical) ligaments', 'Fibromuscular bands from the cervix and upper vagina to the side walls of the pelvis; the main support of the uterus, carrying the uterine vessels.', None, None, None, None, 2, 'Cardinal ligament'),
  'uterosacral-ligaments': P('Uterosacral ligaments', 'From the back of the cervix round the rectum to the sacrum, holding the cervix backwards.', None, None, None, None, 2, 'Uterosacral ligament'),
  'ovarian-ligaments': P('Ovarian ligaments', 'Join each ovary to the uterus below the tube.', None, None, None, None, 1, 'Ovarian ligament'),
  'suspensory-ligaments': P('Suspensory ligaments of the ovary', 'Peritoneal folds from the ovary to the pelvic wall carrying the ovarian vessels (infundibulopelvic ligament).', None, None, None, None, 1, 'Suspensory ligament'),
  'uterovesical-pouch': P('Uterovesical pouch', 'Shallow peritoneal recess between the uterus and bladder.', None, None, None, None, 1),
  'uterine-arteries': P('Uterine arteries', 'Branches of the internal iliac arteries crossing above the ureters to the sides of the uterus, then winding up beside it.', None, None, None, None, 3, 'Uterine artery'),
  'uterine-veins': P('Uterine veins', 'Uterine venous plexus draining to the internal iliac veins.', None, None, None, None, 2, 'Uterine vein'),
 },
 'supply': {
  'arterial': 'Uterus and upper vagina: uterine arteries (internal iliac). Ovaries and tubes: ovarian arteries (aorta) joining the uterine arteries. Lower vagina: vaginal and internal pudendal arteries.',
  'venous': 'Uterine and vaginal venous plexuses to the internal iliac veins; ovarian veins to the inferior vena cava (right) and left renal vein (left).',
  'nerve': UT_N + '. Ovaries: ovarian plexus (T10–T11). Lower vagina: pudendal nerve.',
  'lymph': 'Ovaries, tubes and fundus: para-aortic nodes. Body: external iliac. Cervix and upper vagina: internal and external iliac and sacral. Lower vagina and along the round ligament: superficial inguinal nodes.',
  'notInModel': 'Ovarian and vaginal arteries, the rectum and rectouterine pouch, nerves and nodes are described here but not drawn.',
 },
 'about': 'Female pelvic organs from one body (HuBMAP Visible Human Female) in their own positions, with the endometrium, female urethra and external urethral sphincter drawn by 3D Anatomy.',
 'credit': 'Uterus, cervix, vagina, ovaries, uterine tubes, bladder, ureters, ligaments and uterine vessels: HuBMAP CCF 3D Reference Object Library v1.2, Visible Human Female, CC BY 4.0. Endometrium, female urethra and external urethral sphincter: drawn by 3D Anatomy. Simplified for phones.',
}
