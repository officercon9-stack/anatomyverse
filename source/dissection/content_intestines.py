# Dissection content: small and large intestines. Written from standard anatomy texts; pending expert review.
from content_kidney_heart import P

MID_N = 'Superior mesenteric plexus: sympathetic (T10–T12) and vagus; pain is felt round the umbilicus'
HIND_N = 'Inferior mesenteric plexus: sympathetic (L1–L2) and pelvic splanchnic nerves (S2–S4); pain is felt above the pubis'
SMALL = ['duodenum', 'jejunum', 'ileum', 'terminal-ileum']
LARGE = ['ileocaecal-valve', 'caecum', 'appendix', 'ascending-colon', 'hepatic-flexure', 'transverse-colon', 'splenic-flexure', 'descending-colon', 'sigmoid-colon', 'rectum']
MUC = ['small-intestine-mucosa', 'large-intestine-mucosa']
ART = ['superior-mesenteric-artery', 'inferior-mesenteric-artery', 'ileocolic-artery', 'right-colic-artery', 'middle-colic-artery', 'left-colic-artery', 'sigmoid-arteries', 'marginal-artery']
VEN = ['superior-mesenteric-vein', 'inferior-mesenteric-vein', 'colic-veins', 'rectal-veins']
COLON_TXT = 'Like the rest of the colon it has taeniae coli, haustra and fatty epiploic appendages (see the magnified colon view).'

INTESTINES = {
 'name': 'Intestines', 'short': 'Intestines', 'icon': '🌀', 'model': 'organs/intestines.glb?v=1',
 'tagline': 'Duodenum to rectum, ileocaecal region and mesenteric vessels',
 'frame': SMALL + LARGE,
 'magnify': [{'organ': 'intestinal-wall', 'label': 'Magnify: wall and villi'}, {'organ': 'colon-segment', 'label': 'Magnify: colon (haustra, taeniae)'}],
 'planes': [
  {'id': 'coronal', 'name': 'Coronal', 'type': 'axis', 'normal': [0, 0, 1], 'through': 'caecum', 'toward': [0, 0, 1], 'up': [0, 1, 0]},
  {'id': 'transverse', 'name': 'Transverse (L4)', 'type': 'axis', 'normal': [0, 1, 0], 'through': 'ileum', 'toward': [0, 1, 0], 'up': [0, 0, 1]},
 ],
 'steps': [
  {'name': 'Small and large intestines (anterior)', 'text': 'Jejunum mostly upper left, ileum lower right, framed by the large intestine: caecum and appendix (right iliac fossa), ascending, transverse, descending and sigmoid colon, then the rectum.', 'cut': False, 'view': {'dir': [0, 0.05, 1], 'up': [0, 1, 0]}},
  {'name': 'The colon frame', 'text': 'With the small intestine removed the large intestine forms a frame: the hepatic flexure lies under the liver, the higher splenic flexure near the spleen.', 'cut': False, 'hide': SMALL + ['small-intestine-mucosa'], 'view': {'dir': [0, 0.05, 1], 'up': [0, 1, 0]}},
  {'name': 'Blood supply', 'text': 'Midgut (to two-thirds of the transverse colon): superior mesenteric artery — jejunal, ileal, ileocolic, right colic and middle colic branches. Hindgut: inferior mesenteric artery — left colic, sigmoid and superior rectal. The marginal artery links them along the colon.', 'cut': False, 'ghost': SMALL + LARGE, 'view': {'dir': [0, 0.05, 1], 'up': [0, 1, 0]}},
  {'name': 'Ileocaecal region', 'text': 'The terminal ileum enters the caecum at the ileocaecal valve; the appendix opens from the caecum about 2 cm below, where the three taeniae coli meet.', 'cut': False, 'focus': ['caecum', 'terminal-ileum', 'appendix', 'ileocaecal-valve'], 'view': {'dir': [-0.3, 0.1, 1], 'up': [0, 1, 0]}},
  {'name': 'Duodenum', 'text': 'The C-shaped duodenum, about 25 cm, mostly behind the peritoneum: superior (1st), descending (2nd), horizontal (3rd) and ascending (4th) parts, ending at the duodenojejunal flexure.', 'cut': False, 'hide': ['transverse-colon', 'jejunum', 'hepatic-flexure', 'splenic-flexure', 'large-intestine-mucosa', 'small-intestine-mucosa'], 'focus': ['duodenum'], 'view': {'dir': [0, 0.1, 1], 'up': [0, 1, 0]}},
  {'name': 'Opened (coronal section)', 'text': 'Cut through the caecum and ascending colon: the wall and the pink mucosa line the lumen.', 'cut': True, 'plane': 0},
 ],
 'groups': [
  {'name': 'Small intestine', 'parts': SMALL}, {'name': 'Large intestine', 'parts': LARGE}, {'name': 'Mucosa (inner lining)', 'parts': MUC},
  {'name': 'Arteries', 'parts': ART}, {'name': 'Veins', 'parts': VEN},
 ],
 'vesselParts': ART + VEN,
 'parts': {
  'duodenum': P('Duodenum', 'About 25 cm, C-shaped round the pancreatic head, mostly retroperitoneal. Bile and pancreatic juice enter at the major papilla in the 2nd part, where the foregut meets the midgut.', 'Superior pancreaticoduodenal (gastroduodenal) and inferior pancreaticoduodenal (superior mesenteric) arteries', 'Pancreaticoduodenal veins → portal and superior mesenteric veins', 'Coeliac and superior mesenteric plexuses', 'Pancreaticoduodenal nodes', 3),
  'jejunum': P('Jejunum', 'Upper two-fifths of the small intestine (about 2.5 m), mainly upper left. Wider and thicker-walled than the ileum, with tall circular folds, long vasa recta, few arterial arcades and little mesenteric fat.', 'Jejunal branches of the superior mesenteric artery', 'Jejunal veins → superior mesenteric vein', MID_N, 'Mesenteric nodes → superior mesenteric nodes; lacteals carry absorbed fat (chyle)', 3),
  'ileum': P('Ileum', 'Lower three-fifths (about 3.5 m), mainly lower right. Narrower, with more arcades, short vasa recta, more fat and lymphoid Peyer’s patches. A Meckel’s diverticulum (2% of people) lies about 60 cm from the ileocaecal valve.', 'Ileal branches of the superior mesenteric artery', 'Ileal veins → superior mesenteric vein', MID_N, 'Mesenteric nodes; Peyer’s patches', 3),
  'terminal-ileum': P('Terminal ileum', 'Last part of the ileum, where vitamin B12 (with intrinsic factor) and bile salts are absorbed; a common site of Crohn’s disease.', 'Ileocolic artery', 'Ileocolic vein', MID_N, 'Ileocolic nodes', 2),
  'ileocaecal-valve': P('Ileocaecal valve', 'Lips of the ileum projecting into the caecum that slow entry of ileal contents and limit backflow.', None, None, None, None, 2),
  'caecum': P('Caecum', 'Blind pouch of the large intestine in the right iliac fossa, below the ileocaecal junction; usually covered by peritoneum. ' + COLON_TXT, 'Anterior and posterior caecal branches of the ileocolic artery', 'Ileocolic vein → superior mesenteric vein', MID_N, 'Ileocolic nodes', 3),
  'appendix': P('Vermiform appendix', 'Narrow tube 6–10 cm long from the caecum, rich in lymphoid tissue; its position varies (often retrocaecal). Its base lies under McBurney’s point. Appendicitis pain starts round the umbilicus (T10) and moves to the right iliac fossa.', 'Appendicular artery (from the ileocolic), an end artery, so inflammation can lead to gangrene', 'Appendicular vein → ileocolic vein', MID_N, 'Ileocolic nodes', 3, 'Appendix'),
  'ascending-colon': P('Ascending colon', 'Rises on the right side, usually retroperitoneal. ' + COLON_TXT, 'Ileocolic and right colic arteries', 'Right colic and ileocolic veins → superior mesenteric vein', MID_N, 'Paracolic and right colic nodes', 3),
  'hepatic-flexure': P('Right colic (hepatic) flexure', 'Bend under the right lobe of the liver, in front of the right kidney.', 'Right colic artery', None, MID_N, None, 2, 'Hepatic flexure'),
  'transverse-colon': P('Transverse colon', 'The most mobile part, hanging on the transverse mesocolon; it can sag into the pelvis. The proximal two-thirds are midgut (middle colic artery), the distal third hindgut (left colic artery).', 'Middle colic artery (superior mesenteric) and left colic artery (inferior mesenteric)', 'Middle colic vein → superior mesenteric vein', 'Vagus (proximal two-thirds) and pelvic splanchnic nerves (distal third), with sympathetic fibres', 'Middle colic nodes', 3),
  'splenic-flexure': P('Left colic (splenic) flexure', 'Higher and sharper than the hepatic flexure, held by the phrenicocolic ligament. A watershed between midgut and hindgut supply, vulnerable in ischaemic colitis.', 'Marginal artery (middle and left colic territories meet)', None, None, None, 2, 'Splenic flexure'),
  'descending-colon': P('Descending colon', 'Runs down the left side, retroperitoneal. ' + COLON_TXT, 'Left colic artery', 'Left colic vein → inferior mesenteric vein', HIND_N, 'Left colic nodes', 3),
  'sigmoid-colon': P('Sigmoid colon', 'S-shaped loop on the sigmoid mesocolon, from the pelvic brim to S3. Mobility allows twisting (volvulus); diverticula are common here.', 'Sigmoid arteries (inferior mesenteric)', 'Sigmoid veins → inferior mesenteric vein', HIND_N, 'Sigmoid nodes', 3),
  'rectum': P('Rectum', 'About 12–15 cm from S3 to the anorectal junction; the taeniae spread into a continuous muscle coat and there are no haustra or epiploic appendages.', 'Superior rectal (inferior mesenteric), middle rectal (internal iliac) and inferior rectal (internal pudendal) arteries', 'Superior rectal vein → portal system; middle and inferior rectal veins → internal iliac (a portosystemic anastomosis)', 'Pelvic splanchnic nerves (S2–S4) and hypogastric plexuses', 'Pararectal and inferior mesenteric nodes; lower part to internal iliac nodes', 3),
  'small-intestine-mucosa': P('Small intestine mucosa', 'Velvety lining raised into circular folds and villi that enlarge the absorptive surface (see the magnified wall view).', None, None, None, None, 2, 'Mucosa'),
  'large-intestine-mucosa': P('Large intestine mucosa', 'Flat lining with no villi, packed with straight crypts full of mucus-secreting goblet cells; absorbs water and salts.', None, None, None, None, 2, 'Mucosa'),
  'superior-mesenteric-artery': P('Superior mesenteric artery', 'Artery of the midgut, from the aorta at L1 behind the neck of the pancreas; runs in the root of the mesentery.', None, None, None, None, 3),
  'inferior-mesenteric-artery': P('Inferior mesenteric artery', 'Artery of the hindgut, from the aorta at L3; ends as the superior rectal artery.', None, None, None, None, 3),
  'ileocolic-artery': P('Ileocolic artery', 'Last branch of the superior mesenteric artery to the terminal ileum, caecum, appendix and start of the ascending colon.', None, None, None, None, 2),
  'right-colic-artery': P('Right colic artery', 'Supplies the ascending colon.', None, None, None, None, 1),
  'middle-colic-artery': P('Middle colic artery', 'Runs in the transverse mesocolon to the proximal two-thirds of the transverse colon.', None, None, None, None, 2),
  'left-colic-artery': P('Left colic artery', 'From the inferior mesenteric artery to the distal transverse and descending colon.', None, None, None, None, 1),
  'sigmoid-arteries': P('Sigmoid arteries', 'Two to four branches of the inferior mesenteric artery to the sigmoid colon.', None, None, None, None, 1),
  'marginal-artery': P('Marginal artery (of Drummond)', 'Continuous arterial chain along the inner edge of the colon linking all colic branches; it keeps the colon supplied if one branch is blocked.', None, None, None, None, 2, 'Marginal artery'),
  'superior-mesenteric-vein': P('Superior mesenteric vein', 'Drains the midgut and joins the splenic vein behind the neck of the pancreas to form the portal vein.', None, None, None, None, 2),
  'inferior-mesenteric-vein': P('Inferior mesenteric vein', 'Drains the hindgut and usually ends in the splenic vein.', None, None, None, None, 2),
  'colic-veins': P('Colic and sigmoid veins', 'Accompany the arteries to the superior and inferior mesenteric veins.', None, None, None, None, 1),
  'rectal-veins': P('Rectal veins', 'Superior (portal) and middle and inferior (systemic) rectal veins; they connect in the anal canal.', None, None, None, None, 1),
 },
 'supply': {
  'arterial': 'Foregut part of the duodenum: coeliac trunk (gastroduodenal). Midgut (duodenum below the papilla to two-thirds of the transverse colon): superior mesenteric artery. Hindgut (rest of the colon to the upper anal canal): inferior mesenteric artery. The marginal artery joins the colic branches.',
  'pathway': ['Abdominal aorta', 'Superior / inferior mesenteric arteries', 'Jejunal, ileal and colic branches', 'Arcades and marginal artery', 'Vasa recta', 'Villus and crypt capillaries', 'Mesenteric veins', 'Superior mesenteric + splenic veins', 'Portal vein', 'Liver'],
  'venous': 'All to the portal vein: superior mesenteric vein (midgut) and inferior mesenteric vein (hindgut, via the splenic vein). The lower rectum also drains to systemic veins.',
  'nerve': MID_N + '. ' + HIND_N + '. Enteric plexuses in the wall run peristalsis and secretion.',
  'lymph': 'Lacteals in the villi carry fat as chyle to mesenteric nodes, then superior and inferior mesenteric nodes, the cisterna chyli and thoracic duct.',
  'notInModel': 'Jejunal and ileal arteries, the mesentery and nerves are described here but not drawn.',
 },
 'about': 'The intestines from one body (HuBMAP Visible Human Male) in their own positions. The walls and mucosa were given thickness by 3D Anatomy so that cuts show the lumen.',
 'credit': 'Small intestine (VH_M_Small_Intestine) and large intestine (SBU_M_Intestine_Large, Stony Brook University) and large-intestine vasculature: HuBMAP CCF 3D Reference Object Library v1.2, CC BY 4.0. Wall and mucosa layers built inwards from those surfaces by 3D Anatomy. Simplified for phones.',
}

DRAWN = 'Drawn by 3D Anatomy as a magnified schematic from standard histology; not a scan of real tissue. Pending expert review.'
INTESTINAL_WALL = {
 'name': 'Intestinal wall and villi (magnified)', 'short': 'Wall', 'parent': 'intestines', 'model': 'organs/intestinal-wall.glb?v=1', 'cut': False, 'drawn': True, 'zoom': 0.72,
 'scaleNote': 'Magnified about ×12 · villi are about 0.5–1 mm tall', 'tagline': 'Layers, circular fold and villi',
 'magnify': [{'organ': 'villus', 'label': 'Magnify: one villus'}],
 'planes': [{'id': 'across', 'name': 'Cut across', 'type': 'axis', 'normal': [0, 0, 1], 'through': [0, 0, 0.0108], 'toward': [0, 0, 1], 'up': [0, 1, 0]}],
 'steps': [
  {'name': 'Intestinal wall: layer dissection', 'text': 'Mucosa with villi and crypts on a circular fold (plica circularis), muscularis mucosae, submucosa (forming the core of the fold), circular and longitudinal muscle with the myenteric plexus between them, and serosa.', 'cut': False, 'view': {'dir': [0.75, 0.8, 0.9], 'up': [0, 1, 0]}},
  {'name': 'Cut across', 'text': 'Folds, villi and microvilli together enlarge the absorbing surface about 600 times, to roughly 200 m².', 'cut': True, 'plane': 0},
 ],
 'groups': [{'name': 'Mucosa', 'parts': ['villi', 'crypts', 'lamina-propria', 'muscularis-mucosae']}, {'name': 'Submucosa', 'parts': ['submucosa', 'plica-core', 'submucosal-vessels']}, {'name': 'Muscularis externa and serosa', 'parts': ['circular-muscle', 'myenteric-plexus', 'longitudinal-muscle', 'serosa']}],
 'parts': {
  'villi': P('Villi', 'Finger-like projections of the mucosa covered by enterocytes; each has a lacteal and capillary loop.', None, None, None, None, 3),
  'crypts': P('Intestinal crypts (of Lieberkühn)', 'Glands between the villi where stem cells divide to renew the lining every 3–5 days.', None, None, None, None, 3, 'Crypts'),
  'lamina-propria': P('Lamina propria', 'Connective tissue of the mucosa with immune cells, capillaries and lacteals.', None, None, None, None, 2),
  'plica-core': P('Circular fold (plica circularis)', 'Permanent fold of mucosa and submucosa, tallest in the jejunum; slows the flow and adds surface.', None, None, None, None, 3, 'Circular fold'),
  'muscularis-mucosae': P('Muscularis mucosae', 'Thin muscle that moves the villi.', None, None, None, None, 2),
  'submucosa': P('Submucosa', 'Vessels, lymphatics and the submucosal plexus; in the duodenum it holds Brunner’s glands (alkaline mucus).', None, None, None, None, 3),
  'submucosal-vessels': P('Submucosal vessels', 'Arteries and veins feeding the villi.', None, None, None, None, 1),
  'circular-muscle': P('Circular muscle', 'Inner layer of the muscularis externa; narrows the lumen in peristalsis.', None, None, None, None, 3),
  'myenteric-plexus': P('Myenteric plexus', 'Nerve network controlling peristalsis.', None, None, None, None, 2),
  'longitudinal-muscle': P('Longitudinal muscle', 'Outer layer of the muscularis externa; shortens the gut.', None, None, None, None, 3),
  'serosa': P('Serosa', 'Visceral peritoneum covering the intestine.', None, None, None, None, 2),
 },
 'supply': {'arterial': 'Vasa recta from the mesenteric arcades enter the submucosa and form a plexus feeding the villi.', 'venous': 'Mesenteric veins to the portal vein.', 'nerve': 'Enteric plexuses with vagal and sympathetic input.', 'lymph': 'Lacteals → submucosal lymphatics → mesenteric nodes.'},
 'about': 'The small-intestine wall stepped back like a textbook diagram.', 'credit': DRAWN,
}
VILLUS = {
 'name': 'Intestinal villus (magnified)', 'short': 'Villus', 'parent': 'intestines', 'model': 'organs/villus.glb?v=1', 'cut': True, 'drawn': True, 'zoom': 0.62,
 'scaleNote': 'Magnified about ×250 · a villus is about 0.1 mm wide', 'tagline': 'Enterocytes, goblet cells, lacteal and crypt',
 'planes': [{'id': 'long', 'name': 'Lengthwise', 'type': 'axis', 'normal': [0, 0, 1], 'through': [0, 0, 0], 'toward': [0, 0, 1], 'up': [0, 1, 0]}],
 'steps': [
  {'name': 'Villus cut lengthwise', 'text': 'Columnar enterocytes with a brush border (microvilli) absorb nutrients; goblet cells secrete mucus. In the core, a central lacteal takes up fat and a capillary loop takes up sugars and amino acids. Below opens a crypt with stem cells and Paneth cells.', 'cut': True, 'plane': 0},
  {'name': 'Whole villus', 'text': 'Absorbed fats leave as chylomicrons in the lacteal (lymph); other nutrients go in the capillaries to the portal vein and liver.', 'cut': False, 'ghost': ['villus-core'], 'view': {'dir': [0.5, 0.2, 1], 'up': [0, 1, 0]}},
 ],
 'groups': [{'name': 'Epithelium', 'parts': ['enterocytes', 'brush-border', 'goblet-cells']}, {'name': 'Core', 'parts': ['villus-core', 'lacteal', 'villus-capillaries', 'arteriole', 'venule']}, {'name': 'Crypt', 'parts': ['crypt-cells', 'paneth-cells']}],
 'parts': {
  'enterocytes': P('Enterocytes', 'Absorptive columnar cells; their brush-border enzymes finish digestion of sugars and peptides.', None, None, None, None, 3),
  'brush-border': P('Brush border (microvilli)', 'Thousands of microvilli on each enterocyte, multiplying the surface about 20 times.', None, None, None, None, 2, 'Brush border'),
  'goblet-cells': P('Goblet cells', 'Mucus-secreting cells scattered among the enterocytes, more numerous towards the colon.', None, None, None, None, 3),
  'villus-core': P('Lamina propria (villus core)', 'Connective tissue core with smooth muscle strands and immune cells.', None, None, None, None, 1, 'Core'),
  'lacteal': P('Lacteal', 'Blind-ended lymph capillary in the villus core that absorbs fat as chylomicrons.', None, None, None, None, 3),
  'villus-capillaries': P('Capillary loop', 'Fenestrated capillaries under the epithelium carrying absorbed nutrients to the portal blood.', None, None, None, None, 3, 'Capillaries'),
  'arteriole': P('Arteriole', 'Feeds the villus capillaries.', None, None, None, None, 1),
  'venule': P('Venule', 'Drains to the mesenteric and portal veins.', None, None, None, None, 1),
  'crypt-cells': P('Crypt cells (stem and transit cells)', 'Dividing cells that move up to replace the villus epithelium.', None, None, None, None, 2, 'Crypt cells'),
  'paneth-cells': P('Paneth cells', 'Cells at the crypt base that release antimicrobial proteins (defensins, lysozyme).', None, None, None, None, 2),
 },
 'supply': {'arterial': 'An arteriole at the base of each villus.', 'venous': 'Venule to the portal system.', 'nerve': 'Enteric nerves.', 'lymph': 'Central lacteal.'},
 'about': 'A single small-intestine villus with its crypt.', 'credit': DRAWN,
}
COLON_SEG = {
 'name': 'Colon segment', 'short': 'Colon', 'parent': 'intestines', 'model': 'organs/colon-segment.glb?v=1', 'cut': False, 'drawn': True,
 'scaleNote': 'About life size · drawn schematic', 'tagline': 'Haustra, taeniae coli and epiploic appendages',
 'planes': [{'id': 'long', 'name': 'Opened lengthwise', 'type': 'axis', 'normal': [1, 0, 0], 'through': [0, 0, 0], 'toward': [1, 0, 0], 'up': [0, 1, 0]}],
 'steps': [
  {'name': 'Outside of the colon', 'text': 'Three taeniae coli (bands of longitudinal muscle) gather the wall into sacculations, the haustra; fat-filled epiploic appendages hang from the surface.', 'cut': False, 'view': {'dir': [0.9, 0.5, 0.3], 'up': [0, 1, 0]}},
  {'name': 'Colon (internal view)', 'text': 'Opened, the haustra are separated by crescent-shaped semilunar folds. The lining has no villi, only crypts rich in goblet cells.', 'cut': True, 'plane': 0},
 ],
 'groups': [{'name': 'Colon', 'parts': ['colon-wall', 'colon-mucosa', 'taeniae-coli', 'semilunar-folds', 'epiploic-appendages']}],
 'parts': {
  'colon-wall': P('Haustra (colon wall)', 'Sacculations of the wall between the taeniae; they shift as the colon contracts.', None, None, None, None, 3, 'Haustra'),
  'colon-mucosa': P('Colonic mucosa (with crypts)', 'Flat lining packed with straight crypts of goblet cells; absorbs water and salt.', None, None, None, None, 3, 'Colonic mucosa'),
  'taeniae-coli': P('Taeniae coli', 'Three bands of longitudinal muscle (mesocolic, omental and free) running from the base of the appendix to the rectum, where they spread out.', None, None, None, None, 3),
  'semilunar-folds': P('Semilunar folds', 'Crescent-shaped folds inside the colon between haustra.', None, None, None, None, 3),
  'epiploic-appendages': P('Epiploic appendages', 'Small peritoneal pouches of fat on the colon; can twist and become inflamed (epiploic appendagitis).', None, None, None, None, 3),
 },
 'supply': {'arterial': 'Vasa recta from the marginal artery.', 'venous': 'To the mesenteric veins.', 'nerve': 'Enteric plexuses with autonomic input.', 'lymph': 'Epicolic and paracolic nodes.'},
 'about': 'A short length of colon showing the features that tell the large intestine apart from the small.', 'credit': DRAWN,
}
