# Dissection content: liver, gallbladder and pancreas. Written from standard anatomy texts; pending expert review.
from content_kidney_heart import P

HEP_N = 'Hepatic plexus: sympathetic (coeliac plexus, T7–T10) and vagus; the capsule is supplied by intercostal and phrenic nerves (pain can refer to the right shoulder)'
HEP_L = 'Hepatic nodes at the porta hepatis → coeliac nodes; the bare area also drains through the diaphragm to mediastinal nodes'
PAN_N = 'Vagus (secretion) and coeliac-plexus sympathetic fibres; pain fibres (T6–T10) give epigastric pain that goes through to the back'

def seg(name, code, where, art, portal, vein):
    return P(f'{name}', f'Couinaud segment {code}: {where}. Each segment has its own portal vein branch, hepatic artery branch and bile duct (the portal triad) in its centre, and hepatic veins at its edges, so it can be removed on its own.',
             f'{art} and {portal} (portal vein: about 75% of the liver’s blood)', vein, HEP_N, HEP_L, 2, f'Segment {code}')
SEGS = {
 'segment-1-caudate': seg('Caudate lobe (segment I)', 'I', 'the caudate lobe on the back, between the inferior vena cava and the ligamentum venosum', 'Both right and left hepatic arteries', 'both portal branches', 'Drains straight into the inferior vena cava (why it often enlarges in hepatic vein blockage, Budd–Chiari)'),
 'segment-2': seg('Segment II', 'II', 'left lateral, upper (posterolateral)', 'Left hepatic artery', 'left portal branch', 'Left hepatic vein'),
 'segment-3': seg('Segment III', 'III', 'left lateral, lower (anterolateral)', 'Left hepatic artery', 'left portal branch', 'Left hepatic vein'),
 'segment-4a': seg('Segment IVa', 'IVa', 'left medial, upper part, right of the falciform ligament', 'Left (middle) hepatic artery', 'left portal branch', 'Middle and left hepatic veins'),
 'segment-4b': seg('Segment IVb', 'IVb', 'left medial, lower part (in front of the porta hepatis)', 'Left (middle) hepatic artery', 'left portal branch', 'Middle hepatic vein'),
 'segment-5': seg('Segment V', 'V', 'right anterior, lower (next to the gallbladder bed)', 'Right hepatic artery (anterior branch)', 'right portal branch', 'Middle and right hepatic veins'),
 'segment-6': seg('Segment VI', 'VI', 'right posterior, lower', 'Right hepatic artery (posterior branch)', 'right portal branch', 'Right hepatic vein'),
 'segment-7': seg('Segment VII', 'VII', 'right posterior, upper', 'Right hepatic artery (posterior branch)', 'right portal branch', 'Right hepatic vein'),
 'segment-8': seg('Segment VIII', 'VIII', 'right anterior, upper', 'Right hepatic artery (anterior branch)', 'right portal branch', 'Middle and right hepatic veins'),
}
SEG_IDS = list(SEGS) + ['quadrate-lobe']
BILE = ['right-hepatic-duct', 'left-hepatic-duct', 'common-hepatic-duct', 'cystic-duct', 'common-bile-duct', 'hepatopancreatic-ampulla', 'sphincter-of-oddi']
PANC = ['head-of-pancreas', 'uncinate-process', 'neck-of-pancreas', 'body-of-pancreas', 'tail-of-pancreas']
DUO = ['duodenal-bulb', 'duodenum-1', 'duodenum-2', 'duodenum-3', 'duodenum-4', 'minor-duodenal-papilla']
ART = ['coeliac-trunk', 'common-hepatic-artery', 'proper-hepatic-artery', 'right-hepatic-artery', 'left-hepatic-artery', 'cystic-artery']
VEN = ['portal-vein', 'portal-vein-branches', 'hepatic-veins', 'cystic-vein']
LIG = ['falciform-ligament', 'round-ligament', 'ligamentum-venosum', 'coronary-ligament', 'hepatoduodenal-ligament']

LIVER = {
 'name': 'Liver, gallbladder and pancreas', 'short': 'Liver & pancreas', 'icon': '🟤', 'model': 'organs/liver.glb?v=1',
 'tagline': 'Couinaud segments, porta hepatis, biliary tree, pancreas and duodenum',
 'frame': SEG_IDS + ['gallbladder'] + PANC,
 'explode': True,
 'magnify': [{'organ': 'hepatic-lobule', 'label': 'Magnify: hepatic lobule'}, {'organ': 'pancreas-histology', 'label': 'Magnify: pancreas acini and islet'}],
 'planes': [
  {'id': 'coronal', 'name': 'Coronal (porta hepatis)', 'type': 'axis', 'normal': [0, 0, 1], 'through': 'portal-vein', 'toward': [0, 0, 1], 'up': [0, 1, 0]},
  {'id': 'transverse', 'name': 'Transverse (pancreas)', 'type': 'axis', 'normal': [0, 1, 0], 'through': 'head-of-pancreas', 'toward': [0, 1, 0], 'up': [0, 0, 1]},
  {'id': 'gallbladder', 'name': 'Through the gallbladder', 'type': 'axis', 'normal': [1, 0, 0], 'through': 'gallbladder', 'toward': [-1, 0, 0], 'up': [0, 1, 0]},
 ],
 'steps': [
  {'name': 'Liver with gallbladder (anterior)', 'text': 'From the front the falciform ligament divides the large right lobe from the left lobe; the round ligament runs in its free edge. The fundus of the gallbladder peeps below the lower border at the tip of the right 9th costal cartilage.', 'cut': False, 'view': {'dir': [0, 0.1, 1], 'up': [0, 1, 0]}},
  {'name': 'Couinaud segments', 'text': 'Pulled apart into its eight functional segments (I–VIII). The surgical division into right and left liver follows a line from the gallbladder to the inferior vena cava (Cantlie’s line), not the falciform ligament.', 'cut': False, 'explode': 0.45, 'view': {'dir': [0, 0.15, 1], 'up': [0, 1, 0]}},
  {'name': 'Porta hepatis', 'text': 'From below and behind: the porta hepatis between the caudate lobe (behind) and quadrate lobe (in front), with the gallbladder on the right. Here the portal vein, hepatic artery and hepatic ducts enter and leave.', 'cut': False, 'hide': PANC + DUO, 'view': {'dir': [0.05, -0.8, 0.6], 'up': [0, 0, 1]}},
  {'name': 'Vessels in the liver', 'text': 'With the liver see-through: the portal vein (purple) and hepatic artery (red) branch into the segments together; the three hepatic veins (blue) run between segments to the inferior vena cava.', 'cut': False, 'ghost': SEG_IDS + ['gallbladder'], 'hide': PANC + DUO + LIG, 'focus': ART + VEN, 'view': {'dir': [0, 0.1, 1], 'up': [0, 1, 0]}},
  {'name': 'Bile flow', 'text': 'Bile flows: right and left hepatic ducts → common hepatic duct → (stored in the gallbladder via the cystic duct) → common bile duct, behind the duodenum and through the pancreatic head → joins the main pancreatic duct at the hepatopancreatic ampulla → major duodenal papilla in the 2nd part of the duodenum.', 'cut': False, 'ghost': SEG_IDS + PANC + DUO, 'hide': LIG + ART + VEN, 'focus': BILE + ['gallbladder', 'main-pancreatic-duct', 'duodenum-2'], 'view': {'dir': [-0.2, 0.05, 1], 'up': [0, 1, 0]}},
  {'name': 'Pancreas exposed', 'text': 'With the liver lifted away: the head of the pancreas sits in the C-loop of the duodenum, the uncinate process hooks behind the superior mesenteric vessels, and the neck, body and tail run to the left towards the spleen.', 'cut': False, 'hide': SEG_IDS + LIG + ['gallbladder'], 'view': {'dir': [0, 0.2, 1], 'up': [0, 1, 0]}},
  {'name': 'Section through the porta hepatis', 'text': 'Coronal cut through the portal vein: liver tissue around the branching portal triads, with the gallbladder and duodenum below.', 'cut': True, 'plane': 0},
 ],
 'groups': [
  {'name': 'Liver segments', 'parts': SEG_IDS}, {'name': 'Ligaments', 'parts': LIG}, {'name': 'Gallbladder and bile ducts', 'parts': ['gallbladder'] + BILE},
  {'name': 'Pancreas', 'parts': PANC + ['main-pancreatic-duct']}, {'name': 'Duodenum', 'parts': DUO}, {'name': 'Arteries', 'parts': ART}, {'name': 'Veins', 'parts': VEN},
 ],
 'vesselParts': ART + VEN + BILE + ['main-pancreatic-duct'],
 'parts': dict(SEGS, **{
  'quadrate-lobe': P('Quadrate lobe', 'Part of the left liver (segment IVb) on the underside, between the gallbladder and the fissure for the round ligament, in front of the porta hepatis.', 'Left (middle) hepatic artery', 'Middle hepatic vein', HEP_N, HEP_L, 2),
  'falciform-ligament': P('Falciform ligament', 'Sickle-shaped fold of peritoneum joining the liver to the anterior abdominal wall and diaphragm; marks the anatomical right and left lobes.', None, None, None, None, 2),
  'round-ligament': P('Round ligament (ligamentum teres)', 'Remnant of the left umbilical vein in the free edge of the falciform ligament. Small para-umbilical veins beside it can dilate in portal hypertension (caput medusae).', None, None, None, None, 2),
  'ligamentum-venosum': P('Ligamentum venosum', 'Remnant of the ductus venosus, which carried placental blood past the fetal liver.', None, None, None, None, 1),
  'coronary-ligament': P('Coronary and triangular ligaments', 'Peritoneal reflections from the liver to the diaphragm that surround the bare area.', None, None, None, None, 1),
  'hepatoduodenal-ligament': P('Hepatoduodenal ligament', 'Free edge of the lesser omentum carrying the portal triad: bile duct (right, in front), hepatic artery (left, in front) and portal vein (behind). Pinching it (Pringle manoeuvre) controls bleeding in liver surgery.', None, None, None, None, 2),
  'gallbladder': P('Gallbladder', 'Pear-shaped sac (fundus, body, neck) under the liver that stores and concentrates bile (about 30–50 ml). Contracts after fatty meals (cholecystokinin). Gallstone pain is felt in the right upper quadrant and the right shoulder.', 'Cystic artery, usually from the right hepatic artery (in Calot’s triangle)', 'Cystic veins to the portal vein or straight into the liver', 'Coeliac plexus and vagus; phrenic nerve fibres via the peritoneum', 'Cystic node (Lund’s node) → hepatic nodes', 3),
  'right-hepatic-duct': P('Right hepatic duct', 'Drains bile from the right liver.', None, None, None, None, 2),
  'left-hepatic-duct': P('Left hepatic duct', 'Drains bile from the left liver, including segments I and IV.', None, None, None, None, 2),
  'common-hepatic-duct': P('Common hepatic duct', 'Formed by the right and left hepatic ducts at the porta hepatis; joined by the cystic duct to form the common bile duct.', None, None, None, None, 2),
  'cystic-duct': P('Cystic duct', 'Joins the gallbladder neck to the common hepatic duct; its lining has spiral folds (valve of Heister). A stone here blocks the gallbladder (acute cholecystitis).', None, None, None, None, 2),
  'common-bile-duct': P('Common bile duct', 'About 7–8 cm: runs in the hepatoduodenal ligament, behind the first part of the duodenum, then in a groove on the back of the pancreatic head. A stone or a cancer of the pancreatic head here causes jaundice.', 'Branches of the cystic, hepatic and gastroduodenal arteries', None, None, None, 3),
  'hepatopancreatic-ampulla': P('Hepatopancreatic ampulla (of Vater)', 'Where the common bile duct and main pancreatic duct join before opening on the major duodenal papilla.', None, None, None, None, 2, 'Ampulla of Vater'),
  'sphincter-of-oddi': P('Sphincter of Oddi', 'Smooth muscle round the ampulla controlling the flow of bile and pancreatic juice into the duodenum.', None, None, None, None, 1),
  'main-pancreatic-duct': P('Pancreatic ducts', 'Main pancreatic duct (of Wirsung) running the length of the gland to the ampulla, and the accessory duct (of Santorini) opening on the minor papilla. They come from the embryonic ventral and dorsal buds.', None, None, None, None, 2, 'Pancreatic duct'),
  'head-of-pancreas': P('Head of pancreas', 'Lies in the C-loop of the duodenum in front of the inferior vena cava and right renal vein; the common bile duct runs through its back.', 'Superior and inferior pancreaticoduodenal arteries (from the gastroduodenal and superior mesenteric arteries)', 'Pancreaticoduodenal veins → superior mesenteric and portal veins', PAN_N, 'Pancreaticoduodenal nodes → coeliac and superior mesenteric nodes', 3, 'Head'),
  'uncinate-process': P('Uncinate process', 'Hook of the head that passes behind the superior mesenteric vein and artery.', 'Inferior pancreaticoduodenal arteries', 'Superior mesenteric vein tributaries', PAN_N, None, 2),
  'neck-of-pancreas': P('Neck of pancreas', 'Narrow part in front of the portal vein, formed here by the splenic and superior mesenteric veins.', 'Gastroduodenal and splenic branches', 'Portal vein tributaries', PAN_N, None, 2, 'Neck'),
  'body-of-pancreas': P('Body of pancreas', 'Crosses in front of the aorta and left kidney behind the stomach (the lesser sac between them). The splenic artery winds along its upper border.', 'Branches of the splenic artery (dorsal and great pancreatic arteries)', 'Splenic vein', PAN_N, 'Pancreaticosplenic nodes', 3, 'Body'),
  'tail-of-pancreas': P('Tail of pancreas', 'Ends in the splenorenal ligament at the hilum of the spleen; it holds the most islets of Langerhans.', 'Splenic artery branches', 'Splenic vein', PAN_N, 'Pancreaticosplenic nodes', 3, 'Tail'),
  'duodenal-bulb': P('Duodenal bulb (cap)', 'First 2–3 cm of the duodenum, smooth inside and mobile; the commonest site of duodenal ulcer.', 'Supraduodenal and gastroduodenal branches', None, None, None, 2),
  'duodenum-1': P('Duodenum: superior (1st) part', 'Runs back and to the right at L1.', 'Gastroduodenal artery branches', None, None, None, 2, '1st part'),
  'duodenum-2': P('Duodenum: descending (2nd) part', 'Runs down beside the pancreatic head; bile and pancreatic juice enter at the major papilla on its inner wall.', 'Superior and inferior pancreaticoduodenal arteries', None, None, None, 3, '2nd part'),
  'duodenum-3': P('Duodenum: horizontal (3rd) part', 'Crosses in front of the inferior vena cava and aorta at L3, behind the superior mesenteric vessels.', 'Inferior pancreaticoduodenal artery', None, None, None, 2, '3rd part'),
  'duodenum-4': P('Duodenum: ascending (4th) part', 'Rises to the duodenojejunal flexure, held by the suspensory muscle (ligament of Treitz).', None, None, None, None, 2, '4th part'),
  'minor-duodenal-papilla': P('Minor duodenal papilla', 'Opening of the accessory pancreatic duct, above the major papilla.', None, None, None, None, 1),
  'coeliac-trunk': P('Coeliac trunk', 'Artery of the foregut at T12: left gastric, splenic and common hepatic branches.', None, None, None, None, 1),
  'common-hepatic-artery': P('Common hepatic artery', 'Runs right along the upper border of the pancreas; gives the gastroduodenal artery and continues as the hepatic artery proper.', None, None, None, None, 1),
  'proper-hepatic-artery': P('Hepatic artery proper', 'Runs up in the hepatoduodenal ligament (left of the bile duct, in front of the portal vein) and divides into right and left hepatic arteries. Brings about 25% of the liver’s blood but half its oxygen.', None, None, None, None, 2, 'Hepatic artery'),
  'right-hepatic-artery': P('Right hepatic artery', 'Usually passes behind the common hepatic duct, gives the cystic artery in Calot’s triangle, and divides into anterior and posterior segmental branches.', None, None, None, None, 1),
  'left-hepatic-artery': P('Left hepatic artery', 'Supplies the left liver, with a middle hepatic branch to segment IV.', None, None, None, None, 1),
  'cystic-artery': P('Cystic artery', 'Supplies the gallbladder; found in Calot’s triangle (cystic duct, common hepatic duct, liver) and tied at cholecystectomy.', None, None, None, None, 1),
  'cystic-vein': P('Cystic vein', 'Drains the gallbladder into the portal system or directly into the liver.', None, None, None, None, 1),
  'portal-vein': P('Portal vein', 'Formed behind the neck of the pancreas by the superior mesenteric and splenic veins; carries nutrient-rich blood from the gut and spleen (about 75% of liver blood flow). High pressure here opens portosystemic shunts (varices).', None, None, None, None, 3),
  'portal-vein-branches': P('Right and left portal branches', 'Divide at the porta hepatis and then into segmental branches with the arteries and ducts.', None, None, None, None, 2, 'Portal branches'),
  'hepatic-veins': P('Hepatic veins', 'Right, middle and left hepatic veins run between the segments and drain into the inferior vena cava just below the diaphragm.', None, None, None, None, 2),
 }),
 'supply': {
  'arterial': 'Liver: hepatic artery proper (from the common hepatic artery, coeliac trunk), about 25% of flow. Gallbladder: cystic artery. Pancreas: pancreaticoduodenal arcades (gastroduodenal and superior mesenteric arteries) for the head; splenic artery branches for the body and tail.',
  'pathway': ['Gut and spleen capillaries', 'Superior mesenteric and splenic veins', 'Portal vein', 'Right and left portal branches', 'Segmental branches (with hepatic artery and bile duct)', 'Liver sinusoids', 'Central veins', 'Hepatic veins', 'Inferior vena cava'],
  'venous': 'Liver: portal blood and arterial blood mix in the sinusoids and leave by the central veins and three hepatic veins to the inferior vena cava. Gallbladder: cystic veins. Pancreas: to the splenic, superior mesenteric and portal veins.',
  'nerve': 'Coeliac plexus (sympathetic, T6–T10) and vagus. Liver capsule pain is felt in the right upper quadrant; diaphragmatic irritation refers to the right shoulder (C3–C5). ' + PAN_N + '.',
  'lymph': HEP_L + '. Pancreas: pancreaticoduodenal, pancreaticosplenic, coeliac and superior mesenteric nodes.',
  'notInModel': 'Splenic and superior mesenteric vessels, the pancreaticoduodenal arcades, nerves and nodes are described here but not drawn.',
 },
 'about': 'Liver, gallbladder, biliary tree, pancreas and duodenum from one body, in their own positions, so the bile route and the relations at the porta hepatis are true to life.',
 'credit': 'All structures: HuBMAP CCF 3D Reference Object Library v1.1–1.2, Visible Human Male (liver, gallbladder, biliary tree, ducts, pancreas, small intestine, liver and gallbladder vasculature), CC BY 4.0. Simplified for phones.',
}

DRAWN = 'Drawn by 3D Anatomy as a magnified schematic from standard histology; not a scan of real tissue. Pending expert review.'
LOBULE = {
 'name': 'Hepatic lobule (magnified)', 'short': 'Lobule', 'parent': 'liver', 'model': 'organs/hepatic-lobule.glb?v=1', 'cut': False, 'drawn': True,
 'scaleNote': 'Magnified about ×80 · a lobule is about 1 mm across', 'tagline': 'Plates, sinusoids and portal triads',
 'planes': [{'id': 'across', 'name': 'Cut across', 'type': 'axis', 'normal': [0, 1, 0], 'through': [0, 0.0004, 0], 'toward': [0, 1, 0], 'up': [0, 0, -1]}],
 'steps': [
  {'name': 'Hepatic lobule (3D view)', 'text': 'A hexagonal lobule: plates of hepatocytes radiate from the central vein, with blood-filled sinusoids between them. A portal triad sits at each corner: portal venule, hepatic arteriole and bile ductule.', 'cut': False, 'view': {'dir': [0.55, 0.9, 0.75], 'up': [0, 1, 0]}},
  {'name': 'Cut across', 'text': 'Blood flows inwards from the triads along the sinusoids to the central vein, while bile flows outwards in the bile canaliculi between hepatocytes to the bile ductules: in opposite directions.', 'cut': True, 'plane': 0},
 ],
 'groups': [{'name': 'Lobule', 'parts': ['hepatocyte-plates', 'sinusoids', 'central-vein', 'bile-canaliculi']}, {'name': 'Portal triad', 'parts': ['portal-venules', 'hepatic-arterioles', 'bile-ductules']}],
 'parts': {
  'central-vein': P('Central vein', 'Drains the sinusoids of the lobule; central veins join to form the hepatic veins. Cells round it are the first to die in poor blood flow or paracetamol poisoning (zone 3).', None, None, None, None, 3),
  'hepatocyte-plates': P('Hepatocyte plates', 'Plates one to two cells thick of hepatocytes, which make bile and proteins, store glycogen and detoxify drugs.', None, None, None, None, 3, 'Hepatocyte plates'),
  'sinusoids': P('Sinusoids', 'Wide, leaky capillaries lined by fenestrated endothelium and Kupffer cells (macrophages), carrying mixed portal and arterial blood to the central vein. The space of Disse lies between them and the hepatocytes.', None, None, None, None, 3),
  'portal-venules': P('Portal venule', 'Branch of the portal vein in the portal triad.', None, None, None, None, 2),
  'hepatic-arterioles': P('Hepatic arteriole', 'Branch of the hepatic artery in the portal triad.', None, None, None, None, 2),
  'bile-ductules': P('Bile ductule', 'Collects bile from the canaliculi; joins larger bile ducts.', None, None, None, None, 2),
  'bile-canaliculi': P('Bile canaliculi', 'Tiny channels between neighbouring hepatocytes (about 1 µm wide) that carry bile towards the triads.', None, None, None, None, 2),
 },
 'supply': {'arterial': 'Hepatic arterioles at the triads.', 'venous': 'Portal venules bring gut blood; both drain via sinusoids to the central vein.', 'nerve': 'Autonomic fibres reach the triads only.', 'lymph': 'Lymph forms in the space of Disse and drains to the triads.'},
 'about': 'The classic hexagonal lobule, the traditional structural unit of the liver.', 'credit': DRAWN,
}
PANCREAS_HIST = {
 'name': 'Pancreas acini and islet (magnified)', 'short': 'Pancreas', 'parent': 'liver', 'model': 'organs/pancreas-histology.glb?v=1', 'cut': False, 'drawn': True, 'zoom': 0.8,
 'scaleNote': 'Magnified about ×500 · an islet is about 0.1–0.2 mm across', 'tagline': 'Exocrine acini and an endocrine islet',
 'planes': [{'id': 'across', 'name': 'Section', 'type': 'axis', 'normal': [0, 0, 1], 'through': [0, 0, 0], 'toward': [0, 0, 1], 'up': [0, 1, 0]}],
 'steps': [
  {'name': 'Acini around an islet', 'text': 'Most of the pancreas (about 98%) is exocrine: purple acinar cells in grape-like acini, draining by intercalated ducts into larger ducts. Scattered among them are pale islets of Langerhans, the endocrine part.', 'cut': False, 'view': {'dir': [0.4, 0.4, 1], 'up': [0, 1, 0]}},
  {'name': 'Section through the islet', 'text': 'Beta cells (about 65–80%, insulin) form the core; alpha cells (glucagon) and delta cells (somatostatin) lie mostly at the edge. Dense capillaries carry the hormones away into the portal blood.', 'cut': True, 'plane': 0},
 ],
 'groups': [{'name': 'Exocrine', 'parts': ['acinar-cells', 'centroacinar-cells', 'intercalated-ducts', 'intralobular-duct']}, {'name': 'Endocrine (islet)', 'parts': ['beta-cells', 'alpha-cells', 'delta-cells', 'islet-capillaries']}],
 'parts': {
  'acinar-cells': P('Acinar cells', 'Pyramidal cells packed with zymogen granules of digestive enzymes (trypsinogen, lipase, amylase), released under cholecystokinin.', None, None, None, None, 3),
  'centroacinar-cells': P('Centroacinar cells', 'Start of the intercalated duct inside the acinus; with the duct cells they secrete bicarbonate (stimulated by secretin).', None, None, None, None, 2),
  'intercalated-ducts': P('Intercalated ducts', 'Narrow ducts from each acinus to the intralobular ducts.', None, None, None, None, 2),
  'intralobular-duct': P('Intralobular duct', 'Collects from intercalated ducts; leads to the main pancreatic duct.', None, None, None, None, 2),
  'beta-cells': P('Beta cells', 'Make insulin; destroyed in type 1 diabetes.', None, None, None, None, 3),
  'alpha-cells': P('Alpha cells', 'Make glucagon, which raises blood glucose.', None, None, None, None, 3),
  'delta-cells': P('Delta cells', 'Make somatostatin, which damps insulin and glucagon release.', None, None, None, None, 2),
  'islet-capillaries': P('Islet capillaries', 'Fenestrated capillaries receiving the hormones; they drain to the portal vein, so the liver sees the highest insulin levels.', None, None, None, None, 2),
 },
 'supply': {'arterial': 'Islets get blood first, which then passes on to the acini (insulo-acinar portal system).', 'venous': 'To the splenic, superior mesenteric and portal veins.', 'nerve': 'Vagus stimulates enzyme and insulin release; sympathetic inhibits insulin.', 'lymph': 'Interlobular lymphatics.'},
 'about': 'Exocrine and endocrine pancreas side by side.', 'credit': DRAWN,
}
