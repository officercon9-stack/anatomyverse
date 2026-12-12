# Dissection content: male reproductive organs. Written from standard anatomy texts; pending expert review.
from content_kidney_heart import P

TES_A = 'Testicular artery (from the aorta at L2), with the artery to the vas and the cremasteric artery'
TES_V = 'Pampiniform plexus → testicular vein: right to the inferior vena cava, left to the left renal vein (why varicoceles are commoner on the left)'
TES_N = 'Testicular plexus (sympathetic T10); pain is felt round the umbilicus'
TES_L = 'Para-aortic (lumbar) nodes, not the inguinal nodes'
PEN_A = 'Internal pudendal artery: deep (cavernosal) arteries for erection, dorsal arteries and the artery of the bulb'
PEN_V = 'Deep dorsal vein → prostatic plexus; superficial dorsal vein → external pudendal veins'
PEN_N = 'Dorsal nerve of the penis (pudendal, sensation); cavernous nerves (parasympathetic S2–S4, erection); sympathetic (emission)'
PEN_L = 'Skin to superficial inguinal nodes; glans and urethra to deep inguinal and internal iliac nodes'
CORD = ['vas-deferens', 'cord-coverings', 'testicular-artery', 'pampiniform-plexus', 'genital-branch-gfn']
PEN = ['corpora-cavernosa', 'crura', 'corpus-spongiosum', 'bulb-of-penis', 'glans', 'urethra', 'bulbourethral-glands']
GL = ['seminal-glands', 'prostate', 'ejaculatory-ducts']

MALE = {
 'name': 'Male reproductive organs', 'short': 'Male repro', 'icon': '♂', 'model': 'organs/male-reproductive.glb?v=1',
 'tagline': 'Testis, epididymis, spermatic cord, penis and glands',
 'frame': ['testes', 'epididymides', 'corpora-cavernosa', 'glans', 'scrotum', 'prostate'],
 'hidden': ['rectum'],
 'explode': True,
 'magnify': [{'organ': 'testis-section', 'label': 'Magnify: testis and scrotal layers'}, {'organ': 'seminiferous-tubule', 'label': 'Magnify: seminiferous tubule'}],
 'planes': [
  {'id': 'midsagittal', 'name': 'Midsagittal', 'type': 'axis', 'normal': [1, 0, 0], 'through': [0.0004, 0, 0], 'toward': [1, 0, 0], 'up': [0, 1, 0]},
  {'id': 'shaft', 'name': 'Across the penis', 'type': 'pca', 'parts': ['corpora-cavernosa'], 'axis': 0, 'through': 'corpora-cavernosa', 'toward': [0, -0.6, 1], 'up': [0, 1, 0]},
  {'id': 'testis', 'name': 'Through the testis', 'type': 'axis', 'normal': [0, 0, 1], 'through': 'testes', 'toward': [0, 0, 1], 'up': [0, 1, 0]},
 ],
 'steps': [
  {'name': 'External genital anatomy', 'text': 'The penis (root, body and glans) and the scrotum, a pouch of skin and smooth muscle holding the testes about 2–3 °C below body temperature.', 'cut': False, 'view': {'dir': [0.35, 0.1, 1], 'up': [0, 1, 0]}},
  {'name': 'Testes and spermatic cords', 'text': 'With the scrotum removed: each testis with the epididymis along its back, hanging from the spermatic cord, which carries the vas deferens, testicular artery, pampiniform venous plexus, lymphatics and nerves.', 'cut': False, 'hide': ['scrotum'], 'view': {'dir': [0.35, 0.1, 1], 'up': [0, 1, 0]}},
  {'name': 'Pathway of sperm', 'text': 'Seminiferous tubules (testis) → rete testis → efferent ductules → epididymis (head, body, tail: maturation and storage) → vas deferens through the inguinal canal and over the ureter → ampulla → ejaculatory duct (with the seminal vesicle) through the prostate → urethra.', 'cut': False, 'hide': ['scrotum', 'cord-coverings', 'pampiniform-plexus', 'testicular-artery', 'genital-branch-gfn'], 'ghost': ['bladder', 'prostate', 'corpora-cavernosa', 'corpus-spongiosum', 'crura', 'bulb-of-penis', 'glans'], 'view': {'dir': [0.85, 0.15, 0.5], 'up': [0, 1, 0]}},
  {'name': 'Root and body of the penis', 'text': 'Two corpora cavernosa (dorsal) diverge behind as the crura, fixed to the ischiopubic rami; the corpus spongiosum (ventral) carries the urethra, enlarging behind as the bulb and in front as the glans. Bulbourethral glands lie beside the urethra above the bulb.', 'cut': False, 'hide': ['scrotum', 'testes', 'epididymides'] + CORD, 'view': {'dir': [0.6, -0.55, 0.6], 'up': [0, 1, 0]}},
  {'name': 'Penis in cross-section', 'text': 'Across the body: the paired corpora cavernosa above (erectile tissue filled from the deep arteries), the corpus spongiosum below with the urethra in its centre.', 'cut': True, 'plane': 1, 'focus': ['corpora-cavernosa', 'corpus-spongiosum', 'glans'], 'hide': ['scrotum', 'testes', 'epididymides', 'bladder', 'prostate', 'seminal-glands', 'ejaculatory-ducts'] + CORD},
  {'name': 'Midsagittal section', 'text': 'The whole urethra in the midline: prostatic, membranous and spongy parts from the bladder to the external urethral orifice on the glans.', 'cut': True, 'plane': 0},
 ],
 'groups': [{'name': 'Testis and epididymis', 'parts': ['testes', 'epididymides']}, {'name': 'Scrotum and spermatic cord', 'parts': ['scrotum'] + CORD}, {'name': 'Penis', 'parts': PEN}, {'name': 'Glands and ducts', 'parts': GL}, {'name': 'Neighbours', 'parts': ['bladder', 'rectum']}],
 'parts': {
  'testes': P('Testes', 'Oval glands about 4–5 cm long, covered by the tunica vaginalis and the tough tunica albuginea; inside, about 250 lobules of seminiferous tubules make sperm, and Leydig cells between them make testosterone.', TES_A, TES_V, TES_N, TES_L, 3, 'Testis'),
  'epididymides': P('Epididymis', 'Comma-shaped organ on the back of the testis (head, body, tail): a single coiled duct about 6 m long where sperm mature and are stored.', TES_A, TES_V, TES_N, TES_L, 3, 'Epididymis'),
  'scrotum': P('Scrotum', 'Skin pouch with the dartos smooth muscle; inside, the testis is wrapped by the external spermatic fascia, cremaster, internal spermatic fascia and tunica vaginalis (see the magnified view).', 'External and internal pudendal arteries', 'Matching veins', 'Ilioinguinal and genital branch of the genitofemoral (front); perineal branches of the pudendal and posterior femoral cutaneous (back)', 'Superficial inguinal nodes', 3),
  'vas-deferens': P('Vas deferens', 'Thick-walled duct from the tail of the epididymis up the spermatic cord through the inguinal canal to the prostate; it can be rolled between finger and thumb in the cord.', 'Artery to the vas', None, 'Sympathetic (emission)', None, 3),
  'cord-coverings': P('Coverings of the spermatic cord', 'External spermatic fascia, cremaster muscle and internal spermatic fascia, from the abdominal wall layers; the cremaster raises the testis (cremasteric reflex, L1–L2).', 'Cremasteric artery', None, 'Genital branch of the genitofemoral nerve (cremaster)', None, 1, 'Cord coverings'),
  'testicular-artery': P('Testicular artery', 'Long, thin artery from the aorta at L2, descending in the spermatic cord.', None, None, None, None, 2),
  'pampiniform-plexus': P('Pampiniform plexus and testicular vein', 'Network of veins round the testicular artery that cools arterial blood; joins to form the testicular vein. Dilated, it forms a varicocele.', None, None, None, None, 2, 'Pampiniform plexus'),
  'genital-branch-gfn': P('Genital branch of the genitofemoral nerve', 'Runs in the cord to the cremaster and the skin of the front of the scrotum.', None, None, None, None, 1, 'Genitofemoral nerve (genital br.)'),
  'corpora-cavernosa': P('Corpora cavernosa', 'Paired cylinders of erectile tissue in a thick tunica albuginea, forming the back of the body of the penis.', PEN_A, PEN_V, PEN_N, PEN_L, 3),
  'crura': P('Crura of the penis', 'Back ends of the corpora cavernosa attached to the ischiopubic rami and covered by the ischiocavernosus muscles.', 'Deep arteries of the penis', None, None, None, 2, 'Crus'),
  'corpus-spongiosum': P('Corpus spongiosum', 'Single cylinder of erectile tissue on the underside, surrounding the spongy urethra; it stays softer in erection so the urethra remains open.', 'Artery of the bulb', None, None, None, 3),
  'bulb-of-penis': P('Bulb of the penis', 'Enlarged back end of the corpus spongiosum on the perineal membrane, covered by the bulbospongiosus muscle.', 'Artery of the bulb', None, None, None, 2, 'Bulb'),
  'glans': P('Glans penis', 'Cap formed by the corpus spongiosum, with the corona at its base and the external urethral orifice at its tip; densely supplied by the dorsal nerve.', 'Dorsal arteries', None, 'Dorsal nerve of the penis', 'Deep inguinal nodes', 3, 'Glans'),
  'urethra': P('Male urethra', 'About 18–20 cm from the bladder neck to the external orifice: prostatic, membranous and spongy parts.', None, None, None, None, 2, 'Urethra'),
  'bulbourethral-glands': P('Bulbourethral glands (schematic)', 'Pea-sized glands in the deep perineal pouch whose ducts open into the spongy urethra, adding clear mucus before ejaculation. Drawn as a schematic in the app.', 'Artery of the bulb', None, None, None, 2, 'Bulbourethral gland'),
  'seminal-glands': P('Seminal vesicles', 'Coiled glands behind the bladder producing most of the seminal fluid.', 'Inferior vesical and middle rectal arteries', None, None, None, 2, 'Seminal vesicle'),
  'prostate': P('Prostate', 'Gland round the first part of the urethra adding a thin, slightly acidic fluid; see the bladder and prostate dissection for its zones.', 'Inferior vesical, middle rectal and internal pudendal arteries', 'Prostatic venous plexus', 'Inferior hypogastric plexus', 'Internal iliac and sacral nodes', 2),
  'ejaculatory-ducts': P('Ejaculatory ducts', 'Short ducts through the prostate to the seminal colliculus.', None, None, None, None, 1),
  'bladder': P('Urinary bladder', 'For position only.', None, None, None, None, 1, 'Bladder'),
  'rectum': P('Rectum', 'Behind the prostate and seminal vesicles; the prostate is examined through it.', None, None, None, None, 1),
 },
 'supply': {
  'arterial': 'Testis: testicular arteries (aorta, L2). Scrotum: external and internal pudendal arteries. Penis: internal pudendal artery (deep, dorsal and bulbar branches). Glands: inferior vesical and middle rectal arteries.',
  'pathway': ['Seminiferous tubules', 'Straight tubules', 'Rete testis', 'Efferent ductules', 'Epididymis', 'Vas deferens', 'Ampulla + seminal vesicle duct', 'Ejaculatory duct', 'Prostatic urethra', 'Membranous urethra', 'Spongy urethra', 'External urethral orifice'],
  'venous': TES_V + '. Penis: deep dorsal vein to the prostatic plexus.',
  'nerve': 'Erection: parasympathetic pelvic splanchnic nerves (S2–S4) via the cavernous nerves. Emission: sympathetic (T11–L2). Ejaculation: pudendal nerve to the bulbospongiosus. Sensation: dorsal nerve of the penis (pudendal); scrotum by ilioinguinal, genitofemoral, pudendal and posterior femoral cutaneous nerves.',
  'lymph': 'Testis to para-aortic nodes; scrotum and penile skin to superficial inguinal nodes; glans to deep inguinal and internal iliac nodes.',
  'notInModel': 'Penile arteries and veins, the dorsal nerve, Buck’s fascia and the scrotal layers are described here (and in the magnified view) but not drawn in this model.',
 },
 'about': 'Male reproductive organs as fitted in the 3D Anatomy body: Z-Anatomy testes, epididymides, erectile bodies, glands and urethra, a MakeHuman scrotum, and the spermatic cord parts.',
 'credit': 'Testes, epididymides, corpora, glans, seminal vesicles, prostate, bladder and urethra: Z-Anatomy (CC BY-SA 4.0), as fitted in the app. Scrotum: MakeHuman (CC0). Spermatic cord sheath, artery and pampiniform plexus, and bulbourethral glands: drawn by 3D Anatomy; vas deferens, testicular vessels and genitofemoral nerve: Z-Anatomy. Ejaculatory ducts: HuBMAP (CC BY 4.0). Rectum: BodyParts3D (CC BY-SA 2.1 JP). This model is CC BY-SA 4.0.',
}
