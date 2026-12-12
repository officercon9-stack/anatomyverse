# Dissection content: stomach. Written from standard anatomy texts; pending expert review.
from content_kidney_heart import P

VAG = 'Anterior and posterior vagal trunks (parasympathetic: acid, enzymes, movement); sympathetic from the coeliac plexus, T6–T9'
LYM = 'Gastric, gastro-omental and pyloric nodes → coeliac nodes'
WALL = ['cardia', 'fundus', 'body-of-stomach', 'pyloric-antrum', 'pylorus']
ART = ['abdominal-aorta', 'coeliac-trunk', 'left-gastric-artery', 'splenic-artery', 'common-hepatic-artery', 'gastroduodenal-artery']

STOMACH = {
 'name': 'Stomach', 'short': 'Stomach', 'icon': '🫃', 'model': 'organs/stomach.glb?v=1',
 'tagline': 'Regions, rugae, wall layers and blood supply',
 'frame': WALL + ['submucosa', 'mucosa'],
 'hidden': ['greater-omentum', 'lesser-omentum'],
 'magnify': [{'organ': 'stomach-wall', 'label': 'Magnify: wall layers'}, {'organ': 'gastric-gland', 'label': 'Magnify: gastric gland'}],
 'planes': [
  {'id': 'coronal', 'name': 'Opened (coronal)', 'type': 'axis', 'normal': [0, 0, 1], 'through': 'body-of-stomach', 'toward': [0, 0, 1], 'up': [0, 1, 0]},
  {'id': 'transverse', 'name': 'Across the body', 'type': 'normal-points', 'points': ['fundus', 'pyloric-antrum'], 'at': 0.5, 'toward': [0, 1, 0], 'up': [0, 0, 1]},
  {'id': 'pylorus', 'name': 'Through the pylorus', 'type': 'axis', 'normal': [0, 0, 1], 'through': 'pylorus', 'toward': [0, 0, 1], 'up': [0, 1, 0]},
 ],
 'steps': [
  {'name': 'External view', 'text': 'Cardia where the oesophagus enters, fundus above it, body, pyloric antrum and pylorus leading into the duodenum. The lesser curvature faces up and right; the long greater curvature faces down and left.', 'cut': False, 'view': {'dir': [0, 0, 1], 'up': [0, 1, 0]}},
  {'name': 'Blood supply', 'text': 'Every artery of the stomach comes from the coeliac trunk: left gastric along the lesser curvature, splenic (short gastric and left gastro-omental branches) to the fundus and greater curvature, and common hepatic (right gastric, and gastroduodenal giving the right gastro-omental).', 'cut': False, 'ghost': WALL, 'view': {'dir': [0.1, 0.25, 1], 'up': [0, 1, 0]}},
  {'name': 'Omenta', 'text': 'The lesser omentum joins the lesser curvature to the liver; the greater omentum hangs like an apron from the greater curvature over the intestines.', 'cut': False, 'hide': [], 'show': ['greater-omentum', 'lesser-omentum'], 'view': {'dir': [0, 0, 1], 'up': [0, 1, 0]}},
  {'name': 'Opened stomach', 'text': 'With the front wall removed, the mucosa is thrown into rugae: longitudinal folds that flatten as the stomach fills. They are low in the antrum and absent at the pylorus.', 'cut': True, 'plane': 0},
  {'name': 'Section through the wall', 'text': 'Cut across the body: mucosa (with rugae) inside, then submucosa, then the thick muscular coat covered by serosa. The fine layers are shown in the magnified view.', 'cut': True, 'plane': 1},
  {'name': 'Pyloric sphincter', 'text': 'At the pylorus the circular muscle thickens into the pyloric sphincter, which controls emptying into the duodenum. In infants it can overgrow (hypertrophic pyloric stenosis), causing projectile vomiting.', 'cut': True, 'plane': 2},
 ],
 'groups': [
  {'name': 'Regions (wall: serosa and muscle)', 'parts': WALL},
  {'name': 'Inner layers', 'parts': ['submucosa', 'mucosa']},
  {'name': 'Arteries', 'parts': ART},
  {'name': 'Veins', 'parts': ['gastro-omental-veins']},
  {'name': 'Neighbours', 'parts': ['oesophagus', 'duodenum', 'lesser-omentum', 'greater-omentum']},
 ],
 'vesselParts': ART + ['gastro-omental-veins'],
 'parts': {
  'cardia': P('Cardia', 'Region round the cardiac orifice, where the oesophagus enters at about T11, left of the midline. The lower oesophageal sphincter and the sharp angle with the fundus (angle of His) resist reflux.', 'Left gastric artery (oesophageal branches)', 'Left gastric vein → portal vein; links with oesophageal veins (a portosystemic anastomosis: varices in portal hypertension)', VAG, LYM, 3),
  'fundus': P('Fundus', 'Dome above the level of the cardiac orifice, under the left dome of the diaphragm. It usually holds a gas bubble, seen on an upright X-ray.', 'Short gastric arteries (from the splenic artery)', 'Short gastric veins → splenic vein', VAG, 'Pancreaticosplenic nodes → coeliac nodes', 3),
  'body-of-stomach': P('Body', 'The largest part, from the fundus to the angular incisure on the lesser curvature. Its glands contain parietal cells (acid, intrinsic factor) and chief cells (pepsinogen).', 'Left and right gastric arteries (lesser curvature); left and right gastro-omental arteries (greater curvature)', 'Gastric and gastro-omental veins → portal, splenic and superior mesenteric veins', VAG, LYM, 3, 'Body'),
  'pyloric-antrum': P('Pyloric antrum', 'Funnel from the angular incisure to the pyloric canal. Mixes and grinds food; its G cells release gastrin. A common site of gastric ulcers.', 'Right gastric and right gastro-omental arteries', 'Right gastric vein → portal vein; right gastro-omental vein → superior mesenteric vein', VAG, 'Pyloric and right gastro-omental nodes', 3),
  'pylorus': P('Pylorus', 'Pyloric canal and sphincter at the transpyloric plane (L1), opening into the duodenum. The prepyloric vein marks it at surgery.', 'Right gastric and gastroduodenal branches', 'Prepyloric vein, right gastric vein', VAG, 'Pyloric nodes', 3),
  'submucosa': P('Submucosa', 'Loose connective tissue under the mucosa carrying the larger vessels, lymphatics and the submucosal (Meissner) nerve plexus.', None, None, 'Submucosal plexus (enteric nervous system)', None, 2),
  'mucosa': P('Mucosa and rugae', 'Inner lining with columnar epithelium, gastric pits and glands, resting on a thin muscularis mucosae. It is thrown into rugae when the stomach is empty.', None, None, None, None, 3, 'Rugae (mucosa)'),
  'oesophagus': P('Oesophagus (abdominal part)', 'Short abdominal part (about 1–2 cm) entering the cardia after passing through the diaphragm at T10. The last part here is drawn to join Z-Anatomy’s oesophagus to the cardiac orifice.', 'Oesophageal branches of the left gastric artery', 'Left gastric vein and oesophageal veins', 'Vagal trunks', None, 2, 'Oesophagus'),
  'duodenum': P('Duodenum', 'First part of the small intestine, curving round the head of the pancreas; its first part (duodenal cap) is the commonest site of peptic ulcer.', None, None, None, None, 2),
  'lesser-omentum': P('Lesser omentum', 'Double fold of peritoneum from the lesser curvature and first part of the duodenum to the liver. Its free edge holds the bile duct, hepatic artery and portal vein; behind it is the opening into the lesser sac (epiploic foramen).', None, None, None, None, 2),
  'greater-omentum': P('Greater omentum', 'Four-layered apron of peritoneum and fat from the greater curvature, folding back up to the transverse colon. It moves to wall off infection (the "policeman of the abdomen").', 'Gastro-omental arteries', 'Gastro-omental veins', None, None, 2),
  'abdominal-aorta': P('Abdominal aorta', 'Gives the coeliac trunk at T12, just below the aortic opening of the diaphragm.', None, None, None, None, 1),
  'coeliac-trunk': P('Coeliac trunk', 'Short artery of the foregut at T12 with three branches: left gastric, splenic and common hepatic.', None, None, 'Surrounded by the coeliac plexus', 'Coeliac nodes', 2),
  'left-gastric-artery': P('Left gastric artery', 'Smallest coeliac branch; runs up to the cardia, then along the lesser curvature. Gives oesophageal branches. Ulcers on the lesser curvature can bleed from it.', None, None, None, None, 2),
  'splenic-artery': P('Splenic artery', 'Largest, very winding coeliac branch along the upper border of the pancreas to the spleen; gives the short gastric and left gastro-omental arteries to the stomach.', None, None, None, None, 2),
  'common-hepatic-artery': P('Common hepatic artery', 'Runs to the right and divides into the hepatic artery proper (which gives the right gastric artery) and the gastroduodenal artery.', None, None, None, None, 1),
  'gastroduodenal-artery': P('Gastroduodenal artery', 'Passes behind the first part of the duodenum, where a posterior duodenal ulcer can erode it and bleed heavily; gives the right gastro-omental artery.', None, None, None, None, 1),
  'gastro-omental-veins': P('Gastro-omental veins', 'Run along the greater curvature: the right drains to the superior mesenteric vein, the left to the splenic vein.', None, None, None, None, 1),
 },
 'supply': {
  'arterial': 'All from the coeliac trunk (T12): left gastric artery; right gastric artery (from the hepatic artery); right gastro-omental artery (from the gastroduodenal); left gastro-omental and short gastric arteries (from the splenic). They form arcades along both curvatures.',
  'pathway': ['Abdominal aorta', 'Coeliac trunk', 'Left gastric, splenic and common hepatic arteries', 'Arcades along the lesser and greater curvatures', 'Submucosal plexus of arteries', 'Mucosal capillaries', 'Gastric and gastro-omental veins', 'Portal vein (directly, or via the splenic and superior mesenteric veins)', 'Liver'],
  'venous': 'All to the portal system: left and right gastric veins to the portal vein; left gastro-omental and short gastric veins to the splenic vein; right gastro-omental vein to the superior mesenteric vein. At the cardia, the left gastric vein connects with oesophageal veins that drain to the azygos system.',
  'nerve': 'Parasympathetic: anterior (mainly left vagus) and posterior (mainly right vagus) vagal trunks increase acid secretion and movement. Sympathetic: from the coeliac plexus (T6–T9, greater splanchnic nerves) reduce movement and narrow vessels. Pain is felt in the epigastrium.',
  'lymph': 'Lymph follows the arteries to gastric, gastro-omental, pyloric and pancreaticosplenic nodes, then to the coeliac nodes.',
  'notInModel': 'Right gastric, gastro-omental and short gastric arteries, gastric veins and the vagal trunks are described here but not drawn (not in the source model).',
 },
 'about': 'Stomach in the body’s own position, on the Z-Anatomy stomach shape. The regions, wall layers and rugae were built on that shape by 3D Anatomy; vessels, oesophagus, duodenum and omenta are Z-Anatomy’s.',
 'credit': 'Stomach shape, duodenum, omenta, gastric arteries and gastro-omental veins: Z-Anatomy (CC BY-SA 4.0, derived from BodyParts3D). Regions, wall layers, rugae, the patch closing Z-Anatomy\u2019s viewing window in the front wall, and the last part of the abdominal oesophagus: built by 3D Anatomy on that shape. This model is CC BY-SA 4.0. Simplified for phones.',
}

DRAWN = 'Drawn by 3D Anatomy as a magnified schematic from standard histology; not a scan of real tissue. Pending expert review.'
STOMACH_WALL = {
 'name': 'Stomach wall layers (magnified)', 'short': 'Wall', 'parent': 'stomach', 'model': 'organs/stomach-wall.glb?v=1', 'cut': False, 'drawn': True, 'zoom': 0.72,
 'scaleNote': 'Magnified about ×10 · the whole wall is about 3–5 mm thick', 'tagline': 'Mucosa to serosa',
 'magnify': [{'organ': 'gastric-gland', 'label': 'Magnify: gastric gland'}],
 'planes': [{'id': 'across', 'name': 'Cut across', 'type': 'axis', 'normal': [0, 0, 1], 'through': [0, 0, 0.0108], 'toward': [0, 0, 1], 'up': [0, 1, 0]}],
 'steps': [
  {'name': 'Layer dissection', 'text': 'Each layer is stepped back to show the one below: mucosa (with gastric pits), muscularis mucosae, submucosa, then the muscularis externa in three layers (inner oblique, middle circular, outer longitudinal) and the serosa.', 'cut': False, 'view': {'dir': [0.75, 0.75, 0.9], 'up': [0, 1, 0]}},
  {'name': 'Cut across the wall', 'text': 'In section: gastric glands fill the mucosa; the submucosa carries the larger vessels and the submucosal plexus; the myenteric plexus lies between the circular and longitudinal muscle.', 'cut': True, 'plane': 0},
 ],
 'groups': [
  {'name': 'Mucosa', 'parts': ['mucosa-block', 'gastric-pits', 'gastric-glands', 'muscularis-mucosae']},
  {'name': 'Submucosa', 'parts': ['submucosa-block', 'submucosal-artery', 'submucosal-vein', 'submucosal-plexus']},
  {'name': 'Muscularis externa', 'parts': ['oblique-muscle', 'oblique-fibres', 'circular-muscle', 'circular-fibres', 'myenteric-plexus', 'longitudinal-muscle', 'longitudinal-fibres']},
  {'name': 'Serosa', 'parts': ['serosa']},
 ],
 'parts': {
  'mucosa-block': P('Mucosa', 'Simple columnar epithelium dipping into gastric pits, with glands packed in the lamina propria below.', None, None, None, None, 3, 'Mucosa'),
  'gastric-pits': P('Gastric pits', 'Openings on the surface into which 3–7 glands empty; lined by mucus-secreting surface cells.', None, None, None, None, 2),
  'gastric-glands': P('Gastric glands', 'Tubular glands in the lamina propria; in the body and fundus they hold parietal and chief cells (see the gastric gland view).', None, None, None, None, 3),
  'muscularis-mucosae': P('Muscularis mucosae', 'Thin smooth muscle sheet at the base of the mucosa that moves the mucosa and squeezes the glands.', None, None, None, None, 2),
  'submucosa-block': P('Submucosa', 'Loose connective tissue with larger vessels, lymphatics and the submucosal plexus.', None, None, None, None, 3, 'Submucosa'),
  'submucosal-artery': P('Submucosal artery', 'Branch of the gastric arcades feeding the mucosal capillaries.', None, None, None, None, 1),
  'submucosal-vein': P('Submucosal vein', 'Drains to the gastric veins and the portal system.', None, None, None, None, 1),
  'submucosal-plexus': P('Submucosal (Meissner) plexus', 'Part of the enteric nervous system controlling secretion and local blood flow.', None, None, None, None, 2),
  'oblique-muscle': P('Inner oblique muscle', 'Innermost muscle layer, unique to the stomach; helps churn the contents.', None, None, None, None, 3, 'Oblique layer'),
  'oblique-fibres': P('Oblique fibres', 'Direction of the oblique fibres.', None, None, None, None, 1),
  'circular-muscle': P('Middle circular muscle', 'Thickest layer; forms the pyloric sphincter.', None, None, None, None, 3, 'Circular layer'),
  'circular-fibres': P('Circular fibres', 'Direction of the circular fibres.', None, None, None, None, 1),
  'myenteric-plexus': P('Myenteric (Auerbach) plexus', 'Nerve network between the circular and longitudinal layers controlling movement (peristalsis).', None, None, None, None, 2),
  'longitudinal-muscle': P('Outer longitudinal muscle', 'Outer muscle layer, most marked along the curvatures.', None, None, None, None, 3, 'Longitudinal layer'),
  'longitudinal-fibres': P('Longitudinal fibres', 'Direction of the longitudinal fibres.', None, None, None, None, 1),
  'serosa': P('Serosa', 'Visceral peritoneum: a thin layer of mesothelium and connective tissue covering the stomach.', None, None, None, None, 3),
 },
 'supply': {'arterial': 'Branches of the gastric arcades enter the submucosa and form a plexus feeding the mucosa.', 'venous': 'Mucosal and submucosal veins to the gastric veins and portal vein.', 'nerve': 'Enteric nervous system (submucosal and myenteric plexuses), modulated by the vagus and sympathetic nerves.', 'lymph': 'Lymphatics start in the lamina propria and run in the submucosa to the gastric nodes.'},
 'about': 'The layers of the stomach wall stepped back like a textbook diagram; thicknesses are roughly in proportion.', 'credit': DRAWN,
}
GASTRIC_GLAND = {
 'name': 'Gastric gland (magnified)', 'short': 'Gland', 'parent': 'stomach', 'model': 'organs/gastric-gland.glb?v=1', 'cut': False, 'drawn': True, 'zoom': 0.5,
 'scaleNote': 'Magnified about ×400 · a gland is about 0.4 mm long', 'tagline': 'Cells of a fundic gland',
 'planes': [{'id': 'long', 'name': 'Lengthwise', 'type': 'axis', 'normal': [0, 0, 1], 'through': [0, 0, 0], 'toward': [0, 0, 1], 'up': [0, 1, 0]}],
 'steps': [
  {'name': 'The whole gland', 'text': 'Parietal cells make hydrochloric acid and intrinsic factor (needed to absorb vitamin B12); chief cells make pepsinogen; enteroendocrine cells release hormones such as gastrin and somatostatin.', 'cut': False, 'ghost': ['lamina-propria'], 'view': {'dir': [0.6, 0.25, 1], 'up': [0, 1, 0]}},
  {'name': 'Gland cut lengthwise', 'text': 'From the surface down: gastric pit lined by surface mucous cells; the neck with mucous neck cells (and stem cells); the body with pink parietal cells; chief cells concentrated at the base.', 'cut': True, 'plane': 0},
 ],
 'groups': [{'name': 'Cells', 'parts': ['surface-mucous-cells', 'mucous-neck-cells', 'parietal-cells', 'chief-cells', 'enteroendocrine-cells']}, {'name': 'Surroundings', 'parts': ['gland-lumen', 'lamina-propria']}],
 'parts': {
  'surface-mucous-cells': P('Surface mucous cells', 'Tall columnar cells lining the surface and pits; they secrete a thick alkaline mucus that protects the lining from acid.', None, None, None, None, 3),
  'mucous-neck-cells': P('Mucous neck cells', 'Smaller cells in the gland neck making a thinner mucus; stem cells here renew the lining every few days.', None, None, None, None, 3),
  'parietal-cells': P('Parietal (oxyntic) cells', 'Large pink cells that secrete hydrochloric acid (via the H+/K+ pump, blocked by proton-pump inhibitors) and intrinsic factor. Stimulated by acetylcholine, gastrin and histamine.', None, None, None, None, 3),
  'chief-cells': P('Chief (zymogen) cells', 'Purple-staining cells at the base of the gland that secrete pepsinogen, activated to pepsin by acid.', None, None, None, None, 3),
  'enteroendocrine-cells': P('Enteroendocrine cells', 'Scattered hormone-secreting cells (e.g. G cells with gastrin in the antrum, D cells with somatostatin).', None, None, None, None, 2),
  'gland-lumen': P('Gland lumen', 'Narrow channel carrying secretions up to the pit.', None, None, None, None, 1, 'Lumen'),
  'lamina-propria': P('Lamina propria', 'Connective tissue round the glands with capillaries and immune cells.', None, None, None, None, 1),
 },
 'supply': {'arterial': 'Capillaries of the lamina propria from the submucosal arterial plexus.', 'venous': 'Mucosal venules to the gastric veins.', 'nerve': 'Vagal (acetylcholine) and enteric nerves stimulate secretion.', 'lymph': 'Lamina propria lymphatics.'},
 'about': 'A single fundic (oxyntic) gland from the body of the stomach.', 'credit': DRAWN,
}
