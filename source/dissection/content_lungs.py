# Dissection content: lungs and airway. Written from standard anatomy texts; pending expert review.
from content_kidney_heart import P

PLEX = 'Pulmonary plexus: vagus (narrows bronchi, increases secretions) and sympathetic T1–T5 (widens bronchi)'
LYM = 'Pulmonary and bronchopulmonary (hilar) nodes, then tracheobronchial nodes'

def seg(side, lobe, name, code, bron, art, vein, extra=''):
    sd = 'right' if side == 'R' else 'left'
    return P(f'{name} segment ({code})', f'Bronchopulmonary segment of the {sd} {lobe}, aerated by the {bron} ({"B" + code[1:]}). Each segment is a pyramid with its apex at the hilum and its own bronchus and artery, so it can be removed surgically on its own.{(" " + extra) if extra else ""}',
             f'{art} (runs with the segmental bronchus in the centre of the segment)', f'{vein} (intersegmental veins run between segments and mark the surgical planes)', PLEX, LYM, 2, f'{name} {code}')

SEGS = {
 'right-apical-segment': seg('R', 'upper lobe', 'Apical', 'S1', 'apical segmental bronchus', 'Apical segmental artery (upper lobe branch of the right pulmonary artery)', 'Apical vein → right superior pulmonary vein'),
 'right-posterior-segment': seg('R', 'upper lobe', 'Posterior', 'S2', 'posterior segmental bronchus', 'Posterior segmental artery', 'Posterior vein → right superior pulmonary vein', 'A common site of aspiration pneumonia and abscess when lying on the back.'),
 'right-anterior-segment': seg('R', 'upper lobe', 'Anterior', 'S3', 'anterior segmental bronchus', 'Anterior segmental artery', 'Anterior vein → right superior pulmonary vein'),
 'right-lateral-segment': seg('R', 'middle lobe', 'Lateral', 'S4', 'lateral segmental bronchus', 'Lateral segmental artery (middle lobe artery)', 'Lateral vein → middle lobe vein → right superior pulmonary vein'),
 'right-medial-segment': seg('R', 'middle lobe', 'Medial', 'S5', 'medial segmental bronchus', 'Medial segmental artery (middle lobe artery)', 'Medial vein → middle lobe vein → right superior pulmonary vein', 'It touches the right border of the heart, so pneumonia here blurs the heart border on a chest X-ray.'),
 'right-superior-segment': seg('R', 'lower lobe', 'Superior', 'S6', 'superior segmental bronchus', 'Superior segmental artery (lower lobe artery)', 'Superior vein → right inferior pulmonary vein', 'The first branch off the back of the lower lobe bronchus: inhaled material goes here when lying on the back.'),
 'right-medial-basal-segment': seg('R', 'lower lobe', 'Medial basal', 'S7', 'medial basal segmental bronchus', 'Medial basal segmental artery', 'Basal veins → right inferior pulmonary vein'),
 'right-anterior-basal-segment': seg('R', 'lower lobe', 'Anterior basal', 'S8', 'anterior basal segmental bronchus', 'Anterior basal segmental artery', 'Basal veins → right inferior pulmonary vein'),
 'right-lateral-basal-segment': seg('R', 'lower lobe', 'Lateral basal', 'S9', 'lateral basal segmental bronchus', 'Lateral basal segmental artery', 'Basal veins → right inferior pulmonary vein'),
 'right-posterior-basal-segment': seg('R', 'lower lobe', 'Posterior basal', 'S10', 'posterior basal segmental bronchus', 'Posterior basal segmental artery', 'Basal veins → right inferior pulmonary vein', 'The lowest segment: inhaled material goes here when sitting or standing.'),
 'left-apical-segment': seg('L', 'upper lobe', 'Apical', 'S1', 'apicoposterior segmental bronchus (apical branch)', 'Apical segmental artery (from the left pulmonary artery)', 'Apicoposterior vein → left superior pulmonary vein', 'On the left, S1 and S2 share one bronchus and are often counted as one apicoposterior segment.'),
 'left-posterior-segment': seg('L', 'upper lobe', 'Posterior', 'S2', 'apicoposterior segmental bronchus (posterior branch)', 'Posterior segmental artery', 'Apicoposterior vein → left superior pulmonary vein'),
 'left-anterior-segment': seg('L', 'upper lobe', 'Anterior', 'S3', 'anterior segmental bronchus', 'Anterior segmental artery', 'Anterior vein → left superior pulmonary vein'),
 'left-superior-lingular-segment': seg('L', 'upper lobe (lingula)', 'Superior lingular', 'S4', 'superior lingular bronchus', 'Superior lingular artery', 'Lingular vein → left superior pulmonary vein', 'The lingula is the left lung’s counterpart of the right middle lobe.'),
 'left-inferior-lingular-segment': seg('L', 'upper lobe (lingula)', 'Inferior lingular', 'S5', 'inferior lingular bronchus', 'Inferior lingular artery', 'Lingular vein → left superior pulmonary vein'),
 'left-superior-segment': seg('L', 'lower lobe', 'Superior', 'S6', 'superior segmental bronchus', 'Superior segmental artery', 'Superior vein → left inferior pulmonary vein'),
 'left-medial-basal-segment': seg('L', 'lower lobe', 'Medial basal', 'S7', 'medial basal segmental bronchus', 'Medial basal segmental artery', 'Basal veins → left inferior pulmonary vein', 'Often joined with S8 as one anteromedial basal segment.'),
 'left-anterior-basal-segment': seg('L', 'lower lobe', 'Anterior basal', 'S8', 'anterior basal segmental bronchus', 'Anterior basal segmental artery', 'Basal veins → left inferior pulmonary vein'),
 'left-lateral-basal-segment': seg('L', 'lower lobe', 'Lateral basal', 'S9', 'lateral basal segmental bronchus', 'Lateral basal segmental artery', 'Basal veins → left inferior pulmonary vein'),
 'left-posterior-basal-segment': seg('L', 'lower lobe', 'Posterior basal', 'S10', 'posterior basal segmental bronchus', 'Posterior basal segmental artery', 'Basal veins → left inferior pulmonary vein'),
}
R_SEG = [k for k in SEGS if k.startswith('right')]; L_SEG = [k for k in SEGS if k.startswith('left')]
AIR = ['trachea', 'tracheal-cartilage', 'carina', 'right-main-bronchus', 'left-main-bronchus', 'main-bronchus-cartilage', 'right-upper-lobar-bronchus', 'intermediate-bronchus', 'right-middle-lobar-bronchus', 'right-lower-lobar-bronchus', 'left-upper-lobar-bronchus', 'lingular-bronchus', 'left-lower-lobar-bronchus', 'right-segmental-bronchi', 'left-segmental-bronchi', 'bronchial-cartilage']
VES = ['pulmonary-trunk', 'right-pulmonary-artery', 'left-pulmonary-artery', 'right-segmental-arteries', 'left-segmental-arteries', 'right-pulmonary-veins', 'left-pulmonary-veins', 'right-segmental-veins', 'left-segmental-veins']

LUNGS = {
 'name': 'Lungs', 'short': 'Lungs', 'icon': '🫁', 'model': 'organs/lungs.glb?v=1',
 'tagline': 'Trachea, bronchial tree, all 20 segments and pulmonary vessels',
 'frame': R_SEG + L_SEG,
 'explode': True,
 'magnify': [{'organ': 'alveoli', 'label': 'Magnify: alveoli and blood–air barrier'}],
 'planes': [
  {'id': 'coronal', 'name': 'Coronal', 'type': 'axis', 'normal': [0, 0, 1], 'through': 'carina', 'toward': [0, 0, 1], 'up': [0, 1, 0]},
  {'id': 'transverse', 'name': 'Transverse', 'type': 'axis', 'normal': [0, 1, 0], 'through': 'carina', 'toward': [0, 1, 0], 'up': [0, 0, 1]},
  {'id': 'sagittal-right', 'name': 'Sagittal (right lung)', 'type': 'axis', 'normal': [1, 0, 0], 'through': 'right-hilum', 'toward': [-1, 0, 0], 'up': [0, 1, 0]},
 ],
 'steps': [
  {'name': 'The lungs from the front', 'text': 'Right lung: three lobes (upper, middle, lower) separated by the oblique and horizontal fissures. Left lung: two lobes, with the cardiac notch and lingula. Each colour is one bronchopulmonary segment.', 'cut': False, 'explode': 0, 'view': {'dir': [0, 0, 1], 'up': [0, 1, 0]}},
  {'name': 'Segments pulled apart', 'text': 'Pull the segments apart to see that each is a separate unit: 10 on the right, usually 8–10 on the left. Use the slider to bring them back together.', 'cut': False, 'explode': 0.55, 'view': {'dir': [0.25, 0.1, 1], 'up': [0, 1, 0]}},
  {'name': 'Airway and vessels', 'text': 'With the lung tissue removed: trachea → main bronchi → lobar bronchi → segmental bronchi. The pulmonary arteries (blue, carrying deoxygenated blood) follow the bronchi; the pulmonary veins (red) run between segments.', 'hide': R_SEG + L_SEG, 'cut': False, 'explode': 0, 'view': {'dir': [0, 0, 1], 'up': [0, 1, 0]}},
  {'name': 'Segments around their bronchi', 'text': 'The segments made see-through, so you can see each segmental bronchus and artery entering the middle of its own segment.', 'ghost': R_SEG + L_SEG, 'cut': False, 'explode': 0, 'view': {'dir': [0, 0, 1], 'up': [0, 1, 0]}},
  {'name': 'Coronal section', 'text': 'A cut through the carina and both hila: the cut bronchi and vessels sit in the middle of the segments. Move the cut with the slider.', 'cut': True, 'plane': 0, 'explode': 0},
  {'name': 'Root of the right lung', 'text': 'Seen from the right side with a sagittal cut: at the hilum the bronchus is behind, the pulmonary artery above and in front of it, and the pulmonary veins lowest and most in front.', 'cut': True, 'plane': 2, 'explode': 0, 'hide': L_SEG + ['left-main-bronchus', 'left-upper-lobar-bronchus', 'lingular-bronchus', 'left-lower-lobar-bronchus', 'left-segmental-bronchi', 'left-pulmonary-artery', 'left-segmental-arteries', 'left-pulmonary-veins', 'left-segmental-veins', 'left-hilum']},
 ],
 'groups': [
  {'name': 'Right upper lobe', 'parts': R_SEG[:3]}, {'name': 'Right middle lobe', 'parts': R_SEG[3:5]}, {'name': 'Right lower lobe', 'parts': R_SEG[5:]},
  {'name': 'Left upper lobe', 'parts': L_SEG[:3]}, {'name': 'Lingula (left upper lobe)', 'parts': L_SEG[3:5]}, {'name': 'Left lower lobe', 'parts': L_SEG[5:]},
  {'name': 'Airway', 'parts': AIR}, {'name': 'Pulmonary vessels', 'parts': VES}, {'name': 'Root of the lung', 'parts': ['right-hilum', 'left-hilum']},
 ],
 'vesselParts': VES,
 'parts': dict(SEGS, **{
  'trachea': P('Trachea', 'Airway from the cricoid cartilage (C6) to its division at the sternal angle (T4/5), about 10–12 cm long. Its back wall is flat and muscular (trachealis), lying against the oesophagus.', 'Inferior thyroid and bronchial arteries', 'Inferior thyroid veins', 'Vagus and recurrent laryngeal nerves; sympathetic trunk', 'Pretracheal and paratracheal nodes', 3),
  'tracheal-cartilage': P('Tracheal cartilages', 'Sixteen to twenty C-shaped rings of hyaline cartilage that hold the trachea open. They are open at the back, where the trachealis muscle joins their ends.', None, None, None, None, 3, 'Tracheal rings'),
  'carina': P('Carina', 'Keel-shaped ridge inside the trachea where it divides. Its lining is very sensitive and triggers coughing; enlarged nodes below it widen the angle of the bifurcation.', None, None, 'Vagus (cough reflex)', 'Inferior tracheobronchial (subcarinal) nodes', 3),
  'right-main-bronchus': P('Right main bronchus', 'Shorter (about 2.5 cm), wider and more vertical than the left, so inhaled objects usually enter the right lung. It gives off the upper lobe bronchus before entering the hilum.', 'Bronchial artery', 'Bronchial veins → azygos vein', PLEX, 'Tracheobronchial nodes', 3),
  'left-main-bronchus': P('Left main bronchus', 'About 5 cm long and more horizontal. It passes under the arch of the aorta and in front of the oesophagus and descending aorta.', 'Bronchial arteries (usually two on the left)', 'Bronchial veins → accessory hemiazygos vein', PLEX, 'Tracheobronchial nodes', 3),
  'main-bronchus-cartilage': P('Cartilage of the main bronchi', 'Incomplete cartilage rings like those of the trachea.', None, None, None, None, 1),
  'right-upper-lobar-bronchus': P('Right upper lobe bronchus', 'Arises from the right main bronchus above the pulmonary artery (the "eparterial" bronchus) and divides into apical, posterior and anterior segmental bronchi.', None, None, None, None, 2, 'Upper lobe bronchus'),
  'intermediate-bronchus': P('Intermediate bronchus', 'Continuation of the right main bronchus between the upper lobe bronchus and the middle and lower lobe bronchi.', None, None, None, None, 2),
  'right-middle-lobar-bronchus': P('Right middle lobe bronchus', 'Divides into lateral and medial segmental bronchi.', None, None, None, None, 2, 'Middle lobe bronchus'),
  'right-lower-lobar-bronchus': P('Right lower lobe bronchus', 'Gives the superior segmental bronchus backwards, then four basal segmental bronchi.', None, None, None, None, 2, 'Lower lobe bronchus'),
  'left-upper-lobar-bronchus': P('Left upper lobe bronchus', 'Divides into an upper division (apicoposterior and anterior bronchi) and the lingular bronchus.', None, None, None, None, 2, 'Upper lobe bronchus'),
  'lingular-bronchus': P('Lingular bronchus', 'Lower division of the left upper lobe bronchus, giving the superior and inferior lingular bronchi.', None, None, None, None, 1),
  'left-lower-lobar-bronchus': P('Left lower lobe bronchus', 'Gives the superior segmental bronchus, then the basal segmental bronchi.', None, None, None, None, 2, 'Lower lobe bronchus'),
  'right-segmental-bronchi': P('Segmental bronchi (right)', 'Ten tertiary bronchi, one for each segment (B1–B10). They keep dividing into smaller bronchi and then bronchioles, which have no cartilage.', 'Bronchial arteries', 'Bronchial and pulmonary veins', PLEX, LYM, 2, 'Segmental bronchi'),
  'left-segmental-bronchi': P('Segmental bronchi (left)', 'Eight to ten tertiary bronchi, one for each segment (B1+2 and B7+8 are often shared).', 'Bronchial arteries', 'Bronchial and pulmonary veins', PLEX, LYM, 2, 'Segmental bronchi'),
  'bronchial-cartilage': P('Bronchial cartilage plates', 'Irregular plates of hyaline cartilage in the walls of the lobar and segmental bronchi. They become smaller further out and disappear in bronchioles under about 1 mm wide.', None, None, None, None, 1, 'Cartilage plates'),
  'right-hilum': P('Hilum of the right lung', 'Where the root of the lung enters. From top to bottom: bronchus (upper lobe bronchus highest), pulmonary artery, pulmonary veins (lowest and most anterior).', None, None, PLEX, 'Bronchopulmonary (hilar) nodes', 1, 'Hilum'),
  'left-hilum': P('Hilum of the left lung', 'From top to bottom: pulmonary artery (highest), bronchus, pulmonary veins (lowest and most anterior).', None, None, PLEX, 'Bronchopulmonary (hilar) nodes', 1, 'Hilum'),
  'pulmonary-trunk': P('Pulmonary trunk', 'Carries deoxygenated blood from the right ventricle and divides into the right and left pulmonary arteries below the aortic arch.', None, None, None, None, 2),
  'right-pulmonary-artery': P('Right pulmonary artery', 'Passes behind the ascending aorta and superior vena cava to the right hilum, dividing into upper lobe and descending (interlobar) branches.', None, None, None, None, 2),
  'left-pulmonary-artery': P('Left pulmonary artery', 'Arches over the left main bronchus; joined to the aortic arch by the ligamentum arteriosum.', None, None, None, None, 2),
  'right-segmental-arteries': P('Segmental arteries (right)', 'Branches of the right pulmonary artery, one for each segment, running beside the segmental bronchi. Fitted from Z-Anatomy onto this lung.', None, None, None, None, 1, 'Segmental arteries'),
  'left-segmental-arteries': P('Segmental arteries (left)', 'Branches of the left pulmonary artery, one for each segment. Fitted from Z-Anatomy onto this lung.', None, None, None, None, 1, 'Segmental arteries'),
  'right-pulmonary-veins': P('Right pulmonary veins', 'Superior and inferior right pulmonary veins, carrying oxygenated blood to the left atrium.', None, None, None, None, 2, 'Pulmonary veins'),
  'left-pulmonary-veins': P('Left pulmonary veins', 'Superior and inferior left pulmonary veins, carrying oxygenated blood to the left atrium.', None, None, None, None, 2, 'Pulmonary veins'),
  'right-segmental-veins': P('Segmental veins (right)', 'Veins draining the segments. They run between segments (intersegmental) and join the superior and inferior pulmonary veins. Fitted from Z-Anatomy onto this lung.', None, None, None, None, 1, 'Segmental veins'),
  'left-segmental-veins': P('Segmental veins (left)', 'Intersegmental veins draining to the superior and inferior left pulmonary veins. Fitted from Z-Anatomy onto this lung.', None, None, None, None, 1, 'Segmental veins'),
 }),
 'supply': {
  'arterial': 'Two supplies. The pulmonary arteries bring deoxygenated blood from the right ventricle for gas exchange. The bronchial arteries (from the descending thoracic aorta: usually one on the right, two on the left) feed the bronchi, connective tissue and visceral pleura.',
  'pathway': ['Right ventricle', 'Pulmonary trunk', 'Right and left pulmonary arteries', 'Lobar arteries', 'Segmental arteries (with the bronchi)', 'Arterioles', 'Alveolar capillaries (gas exchange)', 'Venules', 'Intersegmental veins', 'Four pulmonary veins', 'Left atrium'],
  'venous': 'Oxygenated blood returns through four pulmonary veins (two from each lung) to the left atrium. Bronchial veins drain to the azygos vein (right) and accessory hemiazygos vein (left); much bronchial blood also drains into the pulmonary veins.',
  'nerve': 'Pulmonary plexuses at the hila. Parasympathetic fibres from the vagus narrow the bronchi and increase mucus; sympathetic fibres (T1–T5) widen the bronchi. The lungs and visceral pleura feel no pain; the parietal pleura is supplied by the intercostal and phrenic nerves.',
  'lymph': 'A superficial (under the pleura) and a deep (along the bronchi) network drain to pulmonary and bronchopulmonary (hilar) nodes, then to tracheobronchial and paratracheal nodes and the bronchomediastinal trunks.',
  'notInModel': 'Bronchial arteries and veins, nerves, lymph nodes and the pleura are described here but not drawn.',
 },
 'about': 'Lungs, bronchial tree and pulmonary vessels in the body’s own position. Each bronchopulmonary segment is a separate part: tap one to see its bronchus, artery and vein. Use the steps to dissect from the outside in.',
 'credit': 'Lung segments, bronchi, cartilage, trachea and main pulmonary vessels: HuBMAP CCF 3D Reference Object Library v1.4 (Visible Human Male), CC BY 4.0. Segmental pulmonary arteries and veins: Z-Anatomy (CC BY-SA 4.0), fitted onto the HuBMAP bronchial tree by 3D Anatomy. This model is therefore CC BY-SA 4.0. Simplified for phones.',
}
