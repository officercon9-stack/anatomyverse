# Dissection content: larynx. Written from standard anatomy texts; pending expert review.
from content_kidney_heart import P

SLN = 'Superior laryngeal nerve (vagus): internal branch senses above the vocal folds, external branch supplies cricothyroid'
RLN = 'Recurrent laryngeal nerve (vagus): all intrinsic muscles except cricothyroid; sensation below the vocal folds'
ART = 'Superior laryngeal artery (from superior thyroid) above the vocal folds; inferior laryngeal artery (from inferior thyroid) below'
VEN = 'Superior and inferior laryngeal veins → superior and inferior thyroid veins'
LYM_UP = 'Above the vocal folds: deep cervical nodes (upper)'
LYM_LO = 'Below the vocal folds: pretracheal, paratracheal and lower deep cervical nodes'
MUS = ['cricothyroid-muscle', 'posterior-cricoarytenoid', 'lateral-cricoarytenoid', 'transverse-arytenoid', 'oblique-arytenoid', 'thyroarytenoid', 'thyroepiglottic']
MEM = ['thyrohyoid-membrane', 'cricothyroid-ligament', 'quadrangular-membrane', 'conus-elasticus']
CART = ['thyroid-cartilage', 'cricoid-cartilage', 'arytenoid-cartilages', 'corniculate-cartilages', 'epiglottis']

LARYNX = {
 'name': 'Larynx', 'short': 'Larynx', 'icon': '🗣️', 'model': 'organs/larynx.glb?v=1',
 'tagline': 'Cartilages, membranes, muscles and vocal folds',
 'frame': ['thyroid-cartilage', 'cricoid-cartilage', 'epiglottis', 'hyoid-bone'],
 'hidden': ['thyroid-gland', 'laryngopharynx'],
 'explode': True,
 'magnify': [{'organ': 'vocal-fold-layers', 'label': 'Magnify: vocal fold layers'}],
 'planes': [
  {'id': 'midsagittal', 'name': 'Midsagittal', 'type': 'axis', 'normal': [1, 0, 0], 'through': [0.0003, 0, 0], 'toward': [1, 0, 0], 'up': [0, 1, 0]},
  {'id': 'coronal', 'name': 'Coronal', 'type': 'axis', 'normal': [0, 0, 1], 'through': 'vocal-folds', 'toward': [0, 0, -1], 'up': [0, 1, 0]},
  {'id': 'transverse', 'name': 'Transverse (glottis)', 'type': 'axis', 'normal': [0, 1, 0], 'through': 'vocal-ligaments', 'toward': [0, 1, 0], 'up': [0, 0, 1]},
 ],
 'steps': [
  {'name': 'External view (anterior)', 'text': 'From above down: hyoid bone, thyrohyoid membrane, thyroid cartilage (laryngeal prominence), cricothyroid ligament, cricoid cartilage and trachea. The epiglottis rises behind the hyoid.', 'cut': False, 'hide': ['conus-elasticus'], 'view': {'dir': [0, 0.05, 1], 'up': [0, 1, 0]}},
  {'name': 'Cartilages', 'text': 'The skeleton of the larynx: thyroid, cricoid and epiglottis (single); arytenoid and corniculate cartilages (paired). The arytenoids sit on the back of the cricoid and pivot to open and close the vocal folds.', 'cut': False, 'hide': MUS + MEM + ['vocal-folds', 'vocal-ligaments', 'vestibular-folds', 'hyoid-bone', 'trachea'], 'explode': 0, 'view': {'dir': [0.8, 0.25, -0.55], 'up': [0, 1, 0]}},
  {'name': 'Laryngeal muscles', 'text': 'Seen from behind and the side. Posterior cricoarytenoids are the only muscles that open the glottis; lateral cricoarytenoids and the arytenoid muscles close it; cricothyroid tightens the vocal folds; thyroarytenoid shortens and relaxes them.', 'cut': False, 'hide': ['thyrohyoid-membrane', 'hyoid-bone', 'quadrangular-membrane'], 'view': {'dir': [0.75, 0.15, -0.65], 'up': [0, 1, 0]}},
  {'name': 'Internal view (laryngoscopy)', 'text': 'Looking down from above and behind, as with a laryngoscope: epiglottis in front, pink vestibular (false) folds, and below them the pearly white vocal (true) folds bordering the rima glottidis.', 'cut': False, 'hide': ['hyoid-bone', 'thyrohyoid-membrane', 'oblique-arytenoid', 'transverse-arytenoid', 'quadrangular-membrane'], 'view': {'dir': [0, 1, -0.45], 'up': [0, 0, 1]}},
  {'name': 'Midsagittal section', 'text': 'Cut in the midline: the vestibular fold above, the laryngeal ventricle between, the vocal fold below, with the thyroid cartilage in front and cricoid behind and below.', 'cut': True, 'plane': 0},
  {'name': 'Coronal section', 'text': 'Cut through the vocal folds, viewed from behind: vestibule above the vestibular folds, ventricle between the folds, and the subglottic space below, funnelled by the conus elasticus down to the cricoid.', 'cut': True, 'plane': 1},
 ],
 'groups': [
  {'name': 'Cartilages and hyoid', 'parts': CART + ['hyoid-bone']},
  {'name': 'Membranes and ligaments', 'parts': MEM + ['vocal-ligaments']},
  {'name': 'Folds', 'parts': ['vestibular-folds', 'vocal-folds']},
  {'name': 'Intrinsic muscles', 'parts': MUS},
  {'name': 'Neighbours', 'parts': ['trachea', 'thyroid-gland', 'laryngopharynx']},
 ],
 'parts': {
  'thyroid-cartilage': P('Thyroid cartilage', 'Largest cartilage: two laminae meeting in front at the laryngeal prominence (Adam’s apple), with superior and inferior horns. The vocal folds attach to the inner angle.', ART, VEN, None, None, 3),
  'cricoid-cartilage': P('Cricoid cartilage', 'The only complete ring in the airway, shaped like a signet ring: narrow arch in front, tall lamina behind. Level with C6; marks where the pharynx becomes the oesophagus and the larynx becomes the trachea.', 'Inferior laryngeal and cricothyroid arteries', VEN, None, None, 3),
  'arytenoid-cartilages': P('Arytenoid cartilages', 'Pyramid-shaped cartilages on the cricoid lamina. Each has a vocal process (front, for the vocal ligament) and a muscular process (side, for the cricoarytenoid muscles). They glide and rotate to open and close the glottis.', None, None, None, None, 3, 'Arytenoid cartilage'),
  'corniculate-cartilages': P('Corniculate cartilages', 'Small horn-like elastic cartilages on the apex of each arytenoid, in the aryepiglottic folds.', None, None, None, None, 1, 'Corniculate'),
  'epiglottis': P('Epiglottis', 'Leaf-shaped elastic cartilage behind the tongue and hyoid. During swallowing the larynx rises and the epiglottis tips back over the inlet.', 'Superior laryngeal artery', VEN, 'Internal laryngeal nerve (cough reflex)', LYM_UP, 3),
  'hyoid-bone': P('Hyoid bone', 'U-shaped bone at C3 that suspends the larynx by the thyrohyoid membrane; it has no joint with any other bone.', 'Lingual and suprahyoid branches', None, None, None, 2),
  'thyrohyoid-membrane': P('Thyrohyoid membrane', 'Sheet joining the hyoid to the thyroid cartilage, thickened in the midline and at its edges into ligaments. The internal laryngeal nerve and superior laryngeal vessels pierce it.', None, None, None, None, 3),
  'cricothyroid-ligament': P('Cricothyroid ligament', 'Median band between thyroid and cricoid cartilages, felt as a soft gap below the prominence. It is the site of emergency cricothyroidotomy.', None, None, None, None, 3),
  'quadrangular-membrane': P('Quadrangular membrane', 'Upper part of the fibroelastic membrane, from the epiglottis to the arytenoids. Its free upper edge forms the aryepiglottic fold; its lower edge forms the vestibular ligament inside the vestibular fold.', None, None, None, None, 1),
  'conus-elasticus': P('Conus elasticus (drawn)', 'Lower part of the fibroelastic membrane, rising from the cricoid arch to the vocal ligament. Drawn by 3D Anatomy from the cartilage landmarks (not in the source model).', None, None, None, None, 2, 'Conus elasticus'),
  'vocal-ligaments': P('Vocal ligaments (drawn)', 'Free upper edges of the conus elasticus, from the vocal process of each arytenoid to the inner angle of the thyroid cartilage. Drawn by 3D Anatomy between those landmarks.', None, None, None, None, 2, 'Vocal ligament'),
  'vocal-folds': P('Vocal folds (true cords) (drawn)', 'Pearly white folds containing the vocal ligament and vocalis muscle; their edges vibrate to make sound. The gap between them is the rima glottidis, the narrowest part of the adult airway. Drawn by 3D Anatomy along the vocal ligaments.', ART, VEN, RLN, 'Very few lymph vessels at the free edge, which is why early cancers here spread late', 3, 'Vocal fold'),
  'vestibular-folds': P('Vestibular folds (false cords) (drawn)', 'Pink, thicker folds above the vocal folds, covering the vestibular ligaments; they protect the airway and play little part in voice. The space between the two pairs of folds is the laryngeal ventricle. Drawn by 3D Anatomy.', 'Superior laryngeal artery', VEN, 'Internal laryngeal nerve', LYM_UP, 3, 'Vestibular fold'),
  'cricothyroid-muscle': P('Cricothyroid', 'Straight and oblique parts on the outside front of the larynx. Tilts the thyroid cartilage forward on the cricoid, lengthening and tightening the vocal folds (raising pitch). The only intrinsic muscle supplied by the external laryngeal nerve.', 'Cricothyroid branch of the superior thyroid artery', None, 'External laryngeal nerve', None, 3),
  'posterior-cricoarytenoid': P('Posterior cricoarytenoid', 'On the back of the cricoid lamina. Rotates the arytenoids outwards and opens the glottis: the only abductor, so paralysis of both is an emergency.', 'Inferior laryngeal artery', None, 'Recurrent laryngeal nerve', None, 3, 'Posterior cricoarytenoid'),
  'lateral-cricoarytenoid': P('Lateral cricoarytenoid', 'Pulls the muscular process forward, rotating the arytenoids inwards and closing the glottis.', None, None, 'Recurrent laryngeal nerve', None, 2, 'Lateral cricoarytenoid'),
  'transverse-arytenoid': P('Transverse arytenoid', 'The only unpaired intrinsic muscle; draws the arytenoids together to close the back of the glottis.', None, None, 'Recurrent laryngeal nerve', None, 2, 'Transverse arytenoid'),
  'oblique-arytenoid': P('Oblique arytenoid and aryepiglottic', 'Crossing fibres behind the arytenoids, continuing into the aryepiglottic folds; they narrow the laryngeal inlet like a purse-string.', None, None, 'Recurrent laryngeal nerve', None, 1, 'Oblique arytenoid'),
  'thyroarytenoid': P('Thyroarytenoid', 'Runs from the thyroid angle to the arytenoid beside the vocal fold; its inner fibres form the vocalis. Shortens and relaxes the vocal folds (lowering pitch).', None, None, 'Recurrent laryngeal nerve', None, 2, 'Thyroarytenoid'),
  'thyroepiglottic': P('Thyroepiglottic part', 'Fibres of the thyroarytenoid that continue up to the epiglottis and help widen the inlet.', None, None, 'Recurrent laryngeal nerve', None, 1, 'Thyroepiglottic'),
  'trachea': P('Trachea (upper part)', 'Continues from the cricoid at C6.', None, None, None, None, 2),
  'thyroid-gland': P('Thyroid gland', 'Wraps the front of the upper trachea; its isthmus lies over tracheal rings 2–4. The recurrent laryngeal nerves run close behind it, at risk in thyroid surgery.', 'Superior and inferior thyroid arteries', 'Superior, middle and inferior thyroid veins', None, None, 1),
  'laryngopharynx': P('Laryngopharynx', 'Part of the pharynx behind the larynx, with the piriform recesses where swallowed objects can lodge.', None, None, None, None, 1),
 },
 'supply': {
  'arterial': ART + '.',
  'venous': VEN + '.',
  'nerve': 'Vagus. ' + SLN + '. ' + RLN + '. The left recurrent nerve loops under the aortic arch, the right under the subclavian artery; damage gives a hoarse voice.',
  'lymph': LYM_UP + '. ' + LYM_LO + '. The vocal folds themselves have almost none.',
  'notInModel': 'Laryngeal nerves, arteries and the mucosa lining are described here but not drawn.',
 },
 'about': 'Larynx in the body’s own position. Cartilages, membranes and muscles come from Z-Anatomy; the vocal folds, vestibular folds, vocal ligaments and conus elasticus are drawn by 3D Anatomy between their attachments on those cartilages.',
 'credit': 'Cartilages, hyoid, membranes, muscles, trachea, thyroid gland and laryngopharynx: Z-Anatomy (CC BY-SA 4.0, derived from BodyParts3D). Vocal and vestibular folds, vocal ligaments and conus elasticus: drawn by 3D Anatomy. This model is CC BY-SA 4.0. Simplified for phones.',
}

DRAWN = 'Drawn by 3D Anatomy as a magnified schematic from standard histology; not a scan of real tissue. Pending expert review.'
VOCAL_FOLD = {
 'name': 'Vocal fold layers (magnified)', 'short': 'Vocal fold', 'parent': 'larynx', 'model': 'organs/vocal-fold-layers.glb?v=1', 'cut': True,
 'scaleNote': 'Magnified about ×12 · a vocal fold is about 1.5–2 cm long', 'tagline': 'Body-cover layers of the vocal fold', 'drawn': True,
 'planes': [{'id': 'across', 'name': 'Cross-section', 'type': 'axis', 'normal': [0, 0, 1], 'through': [0, 0, 0], 'toward': [0, 0, 1], 'up': [0, 1, 0]}],
 'steps': [
  {'name': 'Layered view', 'text': 'From the surface inwards: stratified squamous epithelium, superficial lamina propria (Reinke’s space), intermediate and deep lamina propria (together the vocal ligament), then the vocalis muscle. The free edge is on the left.', 'cut': True, 'plane': 0},
  {'name': 'Fibres of each layer', 'text': 'Elastic fibres run in the intermediate layer and collagen fibres in the deep layer, along the length of the fold; vocalis muscle fibres lie deepest. The loose cover slides over the stiffer body as a wave during voice.', 'cut': True, 'plane': 0, 'ghost': ['epithelium', 'superficial-lamina-propria', 'intermediate-lamina-propria', 'deep-lamina-propria', 'vocalis-muscle'], 'view': {'dir': [0.4, 0.5, 1], 'up': [0, 1, 0]}},
 ],
 'groups': [
  {'name': 'Cover', 'parts': ['epithelium', 'superficial-lamina-propria']},
  {'name': 'Vocal ligament', 'parts': ['intermediate-lamina-propria', 'deep-lamina-propria', 'elastic-fibres', 'collagen-fibres']},
  {'name': 'Body', 'parts': ['vocalis-muscle', 'muscle-fibres']},
 ],
 'parts': {
  'epithelium': P('Stratified squamous epithelium', 'Non-keratinised stratified squamous epithelium over the vibrating edge (the rest of the larynx has respiratory epithelium). It withstands the constant contact of vibration.', None, None, None, None, 3, 'Epithelium'),
  'superficial-lamina-propria': P('Superficial lamina propria (Reinke’s space)', 'Loose, jelly-like layer with few fibres that lets the cover ripple. Fluid collecting here (Reinke’s oedema, often in smokers) gives a deep, husky voice.', None, None, None, 'Very few lymph vessels', 3, 'Superficial lamina propria'),
  'intermediate-lamina-propria': P('Intermediate lamina propria', 'Rich in elastic fibres; with the deep layer it forms the vocal ligament.', None, None, None, None, 3, 'Intermediate lamina propria'),
  'deep-lamina-propria': P('Deep lamina propria', 'Dense collagen fibres; the stiff part of the vocal ligament.', None, None, None, None, 3, 'Deep lamina propria'),
  'vocalis-muscle': P('Vocalis (thyroarytenoid) muscle', 'The body of the vocal fold; changing its tension alters pitch and quality.', 'Laryngeal arteries', 'Laryngeal veins', 'Recurrent laryngeal nerve', None, 3, 'Vocalis muscle'),
  'elastic-fibres': P('Elastic fibres', 'Stretchy fibres of the intermediate layer that let the fold recoil after each vibration.', None, None, None, None, 2),
  'collagen-fibres': P('Collagen fibres', 'Tough fibres of the deep layer resisting overstretching.', None, None, None, None, 2),
  'muscle-fibres': P('Vocalis muscle fibres', 'Skeletal muscle fibres running along the fold.', None, None, None, None, 2),
 },
 'supply': {'arterial': 'Superior and inferior laryngeal arteries.', 'venous': 'Laryngeal veins to the thyroid veins.', 'nerve': 'Recurrent laryngeal nerve (vocalis); sensation below the folds also by the recurrent nerve.', 'lymph': 'Almost none in the free edge.'},
 'about': 'The body-cover structure of the vocal fold, as seen in a cross-section under the microscope. Layers are drawn at roughly their relative thicknesses.',
 'credit': DRAWN,
}
