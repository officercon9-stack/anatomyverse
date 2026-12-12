# Dissection content: bladder, prostate and male urethra. Written from standard anatomy texts; pending expert review.
from content_kidney_heart import P

VES_A = 'Superior and inferior vesical arteries (internal iliac)'
VES_V = 'Vesical venous plexus (with the prostatic plexus) → internal iliac veins'
VES_N = 'Parasympathetic pelvic splanchnic nerves S2–S4 (contract the detrusor: voiding); sympathetic T11–L2 (relax the detrusor, close the bladder neck); pudendal nerve S2–S4 (external sphincter)'
VES_L = 'External and internal iliac nodes'
PROS_A = 'Inferior vesical, middle rectal and internal pudendal arteries'
PROS_V = 'Prostatic venous plexus → internal iliac veins; it also connects with the vertebral venous plexus (a route for bone metastases)'
PROS_N = 'Inferior hypogastric plexus; the cavernous nerves for erection run just outside the capsule at the back and sides'
PROS_L = 'Internal iliac and sacral nodes'
BL = ['bladder-dome', 'bladder-base', 'bladder-mucosa', 'trigone', 'ureteric-orifices', 'internal-urethral-sphincter']
PR = ['peripheral-zone', 'central-zone', 'transition-zone', 'anterior-fibromuscular-stroma', 'prostate-base-apex']
SEM = ['seminal-vesicles', 'vas-deferens', 'ejaculatory-ducts', 'prostatic-utricle', 'seminal-colliculus', 'prostatic-ducts']
UR = ['prostatic-urethra', 'membranous-spongy-urethra', 'external-urethral-sphincter']

BLADDER = {
 'name': 'Bladder, prostate and male urethra', 'short': 'Bladder & prostate', 'icon': '💧', 'model': 'organs/bladder.glb?v=1',
 'tagline': 'Bladder, trigone, ureters, prostate zones and urethra',
 'frame': BL + PR + ['seminal-vesicles'],
 'explode': True,
 'magnify': [{'organ': 'urinary-wall', 'label': 'Magnify: bladder and ureter wall'}],
 'planes': [
  {'id': 'coronal', 'name': 'Opened (coronal)', 'type': 'axis', 'normal': [0, 0, 1], 'through': 'trigone', 'toward': [0, 0, 1], 'up': [0, 1, 0]},
  {'id': 'midsagittal', 'name': 'Midsagittal', 'type': 'axis', 'normal': [1, 0, 0], 'through': 'prostatic-urethra', 'toward': [1, 0, 0], 'up': [0, 1, 0]},
  {'id': 'prostate', 'name': 'Across the prostate', 'type': 'axis', 'normal': [0, 1, 0], 'through': 'transition-zone', 'toward': [0, 1, 0], 'up': [0, 0, 1]},
 ],
 'steps': [
  {'name': 'Bladder and prostate', 'text': 'The bladder sits behind the pubic bones; the prostate surrounds the first part of the urethra below it, with the seminal vesicles behind. The ureters enter the back of the bladder.', 'cut': False, 'view': {'dir': [0.45, 0.2, 1], 'up': [0, 1, 0]}},
  {'name': 'Ureters', 'text': 'Each ureter (25–30 cm) runs from the renal pelvis down over the psoas and pelvic brim to the bladder, which it enters obliquely: this tunnel acts as a valve against reflux. Stones lodge at the pelviureteric junction, the pelvic brim and the bladder wall.', 'cut': False, 'focus': ['ureters', 'bladder-dome'], 'view': {'dir': [0.25, 0.05, 1], 'up': [0, 1, 0]}},
  {'name': 'Opened bladder', 'text': 'With the front removed: the smooth triangular trigone between the two ureteric orifices and the internal urethral orifice, the rest of the lining folded (when empty) over the detrusor muscle.', 'cut': True, 'plane': 0},
  {'name': 'Prostate zones', 'text': 'Cut across the prostate (McNeal zones): peripheral zone behind and to the sides (about 70% of the gland, where most cancers arise, felt on rectal examination); central zone round the ejaculatory ducts; transition zone round the urethra (where benign enlargement starts); anterior fibromuscular stroma in front.', 'cut': True, 'plane': 2, 'focus': PR, 'view': {'dir': [0, 1, 0.05], 'up': [0, 0, 1]}},
  {'name': 'Midsagittal section', 'text': 'The urethra in the midline: prostatic part with the seminal colliculus, prostatic utricle and openings of the ejaculatory ducts; the short membranous part through the external urethral sphincter; then the spongy part.', 'cut': True, 'plane': 1, 'focus': PR + ['prostatic-urethra', 'external-urethral-sphincter', 'trigone', 'seminal-vesicles'], 'view': {'dir': [1, 0, 0], 'up': [0, 1, 0]}},
  {'name': 'Seminal vesicles and vas deferens', 'text': 'From behind: each vas deferens widens into an ampulla and joins the duct of the seminal vesicle to form an ejaculatory duct, which runs through the prostate.', 'cut': False, 'view': {'dir': [0.3, 0.25, -1], 'up': [0, 1, 0]}},
 ],
 'groups': [{'name': 'Bladder', 'parts': BL}, {'name': 'Ureters', 'parts': ['ureters']}, {'name': 'Prostate', 'parts': PR + ['prostatic-ducts']}, {'name': 'Seminal tract', 'parts': ['seminal-vesicles', 'vas-deferens', 'ejaculatory-ducts', 'prostatic-utricle', 'seminal-colliculus']}, {'name': 'Urethra and sphincters', 'parts': UR}],
 'parts': {
  'bladder-dome': P('Bladder: dome (apex and body)', 'Upper, peritoneum-covered part that rises into the abdomen as the bladder fills (capacity about 400–600 ml). Its wall is the detrusor smooth muscle.', VES_A, VES_V, VES_N, VES_L, 3, 'Dome'),
  'bladder-base': P('Bladder: base (fundus)', 'Back and lower part facing the rectum (in the male) or vagina (in the female), carrying the trigone inside.', VES_A, VES_V, VES_N, VES_L, 3, 'Base'),
  'bladder-mucosa': P('Bladder mucosa (urothelium)', 'Transitional epithelium (urothelium) that stretches as the bladder fills; folded into rugae when empty except over the trigone. Drawn as a layer on the inner wall.', None, None, None, None, 2, 'Mucosa'),
  'trigone': P('Trigone', 'Smooth triangle between the two ureteric orifices and the internal urethral orifice, with a firmly attached lining; its sensitive mucosa signals fullness.', 'Inferior vesical artery', VES_V, VES_N, VES_L, 3),
  'ureteric-orifices': P('Ureteric orifices', 'Slit-like openings of the ureters at the upper corners of the trigone, joined by the interureteric ridge.', None, None, None, None, 2),
  'internal-urethral-sphincter': P('Internal urethral sphincter (bladder neck)', 'Smooth muscle at the bladder neck under sympathetic control; it closes during ejaculation so semen does not enter the bladder.', None, None, 'Sympathetic (T11–L2)', None, 2, 'Internal sphincter'),
  'ureters': P('Ureters', 'Muscular tubes with peristalsis carrying urine to the bladder. In the pelvis the vas deferens crosses above each ureter (in the female the uterine artery does: "water under the bridge").', 'Renal, gonadal, aortic, common and internal iliac and vesical branches along the way', 'Matching veins', 'Renal, aortic and hypogastric plexuses; pain T11–L2 (loin to groin)', 'Lateral aortic and iliac nodes', 3),
  'prostatic-urethra': P('Prostatic urethra', 'About 3 cm through the prostate; the widest part of the urethra. On its back wall: the seminal colliculus with the ejaculatory ducts and prostatic ducts opening beside it.', None, None, None, None, 3),
  'membranous-spongy-urethra': P('Membranous and spongy urethra', 'Membranous part (1–2 cm, narrowest and least distensible) through the external sphincter; then the spongy part (about 15 cm) in the corpus spongiosum, receiving the bulbourethral glands and ending at the external meatus.', 'Internal pudendal artery branches', None, 'Pudendal nerve', 'Internal iliac and deep inguinal nodes', 3, 'Membranous / spongy urethra'),
  'external-urethral-sphincter': P('External urethral sphincter (drawn)', 'Voluntary striated muscle round the membranous urethra, supplied by the pudendal nerve. Not in the source model; drawn by 3D Anatomy round the urethra just below the prostatic apex.', 'Internal pudendal artery', None, 'Pudendal nerve (S2–S4)', None, 2, 'External sphincter'),
  'peripheral-zone': P('Peripheral zone', 'Back and sides of the prostate, about 70% of the glandular tissue; most prostate cancers arise here and can be felt through the rectum.', PROS_A, PROS_V, PROS_N, PROS_L, 3),
  'central-zone': P('Central zone', 'Cone round the ejaculatory ducts at the base, about 25% of the gland.', PROS_A, PROS_V, PROS_N, PROS_L, 3),
  'transition-zone': P('Transition zone', 'Two small lobes round the upper prostatic urethra (about 5%); benign prostatic hyperplasia starts here and squeezes the urethra.', PROS_A, PROS_V, PROS_N, PROS_L, 3),
  'anterior-fibromuscular-stroma': P('Anterior fibromuscular stroma', 'Front of the prostate, made of fibrous tissue and smooth muscle with no glands.', None, None, None, None, 2, 'Anterior stroma'),
  'prostate-base-apex': P('Base and apex of prostate', 'The base lies against the bladder neck; the apex rests on the external sphincter.', None, None, None, None, 1, 'Base / apex'),
  'seminal-vesicles': P('Seminal vesicles', 'Coiled glands about 5 cm long behind the bladder, making about 70% of semen volume (rich in fructose).', 'Inferior vesical and middle rectal arteries', 'Vesical and prostatic plexuses', 'Inferior hypogastric plexus', 'Internal and external iliac nodes', 3),
  'vas-deferens': P('Vas deferens (ductus deferens)', 'About 45 cm from the tail of the epididymis through the inguinal canal to the prostate, with a thick muscular wall; its ampulla lies behind the bladder. Cut at vasectomy.', 'Artery to the vas (from the superior or inferior vesical)', None, 'Sympathetic (emission)', None, 2, 'Vas deferens'),
  'ejaculatory-ducts': P('Ejaculatory ducts', 'Formed by the vas and seminal vesicle duct; about 2 cm through the prostate to open on the seminal colliculus.', None, None, None, None, 2),
  'prostatic-utricle': P('Prostatic utricle', 'Small blind pouch in the colliculus, a remnant of the paramesonephric duct (the male counterpart of the uterus and upper vagina).', None, None, None, None, 1),
  'seminal-colliculus': P('Seminal colliculus (verumontanum)', 'Rounded ridge on the back wall of the prostatic urethra where the utricle and ejaculatory ducts open; a landmark in prostate surgery.', None, None, None, None, 2, 'Seminal colliculus'),
  'prostatic-ducts': P('Prostatic ducts', 'Many small ducts opening into the prostatic sinuses either side of the colliculus.', None, None, None, None, 1),
 },
 'supply': {
  'arterial': 'Bladder: superior and inferior vesical arteries (internal iliac). Prostate and seminal vesicles: inferior vesical, middle rectal and internal pudendal arteries. Ureters: segmental branches from renal, gonadal, aortic and iliac vessels.',
  'venous': 'Vesical and prostatic venous plexuses drain to the internal iliac veins; the prostatic plexus connects with the vertebral venous plexus.',
  'nerve': 'Voiding: parasympathetic pelvic splanchnic nerves (S2–S4) contract the detrusor. Storage: sympathetic (T11–L2) relaxes the detrusor and closes the bladder neck; the pudendal nerve keeps the external sphincter closed. Stretch sensation travels with the parasympathetic fibres.',
  'lymph': 'External and internal iliac nodes; prostate also to sacral nodes.',
  'notInModel': 'Vesical arteries, venous plexuses, nerves and nodes are described here but not drawn.',
 },
 'about': 'Male bladder, ureters, prostate, seminal tract and urethra from one body (HuBMAP Visible Human Male), in their own positions.',
 'credit': 'Bladder, ureters, urethra, prostate (zones, ducts, utricle, colliculus), seminal vesicles, vas deferens and ejaculatory ducts: HuBMAP CCF 3D Reference Object Library v1.2, Visible Human Male, CC BY 4.0. Bladder mucosa layer and external urethral sphincter: drawn by 3D Anatomy. Simplified for phones.',
}
