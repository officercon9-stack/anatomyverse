# Magnified lung views drawn by 3D Anatomy (schematic). Pending expert review.
from content_kidney_heart import P
DRAWN = 'Drawn by 3D Anatomy as a magnified schematic from standard histology measurements; not a scan of real tissue. Pending expert review.'

ALVEOLI = {
 'name': 'Alveoli (magnified)', 'short': 'Alveoli', 'parent': 'lungs', 'model': 'organs/alveoli.glb?v=1', 'cut': False, 'zoom': 0.72,
 'scaleNote': 'Magnified about ×150 · each alveolus is about 0.2 mm across',
 'tagline': 'Terminal bronchiole to alveolar sacs', 'explode': False,
 'magnify': [{'organ': 'blood-air-barrier', 'label': 'Magnify: blood–air barrier'}],
 'planes': [{'id': 'long', 'name': 'Lengthwise cut', 'type': 'axis', 'normal': [0, 0, 1], 'through': [0, 0, 0], 'toward': [0, 0, 1], 'up': [0, 1, 0]}],
 'steps': [
  {'name': 'From bronchiole to alveoli', 'text': 'Air passes from a terminal bronchiole (the last purely conducting airway) into a respiratory bronchiole, whose wall has a few alveoli, then along an alveolar duct lined with alveoli, and ends in alveolar sacs.', 'cut': False},
  {'name': 'Capillaries on the alveoli', 'text': 'A pulmonary arteriole (blue, deoxygenated blood) branches into a dense capillary net over the alveolar walls; blood leaves oxygenated through a pulmonary venule (red).', 'cut': False, 'hide': ['smooth-muscle']},
  {'name': 'Opened lengthwise', 'text': 'Cut open, the alveoli are thin-walled cups that open into the duct and sacs. Each lung has about 300–500 million of them, with a surface of roughly 70 m².', 'cut': True, 'plane': 0},
 ],
 'groups': [
  {'name': 'Airways', 'parts': ['terminal-bronchiole', 'smooth-muscle', 'respiratory-bronchiole', 'alveolar-duct', 'alveolar-sac']},
  {'name': 'Gas exchange', 'parts': ['alveoli', 'capillaries']},
  {'name': 'Vessels', 'parts': ['pulmonary-arteriole', 'pulmonary-venule']},
 ],
 'parts': {
  'terminal-bronchiole': P('Terminal bronchiole', 'Last part of the conducting airway, under 0.5 mm wide. No cartilage and no glands; lined by ciliated cells and club (Clara) cells, with smooth muscle in its wall.', 'Bronchial arteries', None, 'Vagus (narrows) and sympathetic (widens) via smooth muscle', None, 3),
  'smooth-muscle': P('Smooth muscle', 'Spiral bundles of smooth muscle around the bronchiole. Their contraction narrows the airway, as in asthma.', None, None, 'Parasympathetic (vagus) contracts; adrenaline via β2 receptors relaxes', None, 2),
  'respiratory-bronchiole': P('Respiratory bronchiole', 'First airway where gas exchange happens: scattered alveoli open from its wall.', None, None, None, None, 3),
  'alveolar-duct': P('Alveolar duct', 'Passage whose wall is made almost entirely of alveolar openings.', None, None, None, None, 3),
  'alveolar-sac': P('Alveolar sac', 'Blind end of an alveolar duct where several alveoli open into a shared space.', None, None, None, None, 2),
  'alveoli': P('Alveoli', 'Thin-walled air sacs, about 0.2 mm across, where oxygen and carbon dioxide cross between air and blood. Their walls are lined by flat type I cells and rounded type II cells (which make surfactant).', 'Pulmonary capillaries (gas exchange)', 'Pulmonary venules', None, None, 3),
  'capillaries': P('Alveolar capillaries', 'A dense net of capillaries, each about 8 µm wide, in the alveolar walls. Red cells pass through in about 0.75 s, which is enough time to load oxygen fully.', None, None, None, None, 3),
  'pulmonary-arteriole': P('Pulmonary arteriole', 'Branch of the pulmonary artery bringing deoxygenated blood. Low oxygen in a region makes these arterioles constrict (hypoxic vasoconstriction), sending blood to better-aired alveoli.', None, None, None, None, 2),
  'pulmonary-venule': P('Pulmonary venule', 'Carries oxygenated blood towards the pulmonary veins and left atrium.', None, None, None, None, 2),
 },
 'supply': {'arterial': 'Pulmonary arterioles bring deoxygenated blood to the alveolar capillaries; the bronchial arteries feed the bronchiole walls.', 'venous': 'Pulmonary venules → pulmonary veins → left atrium.', 'nerve': 'Bronchiolar smooth muscle: vagus (contracts) and sympathetic (relaxes, mainly via circulating adrenaline).', 'lymph': 'Lymph vessels start at the level of the respiratory bronchioles; the alveolar walls themselves have none.'},
 'about': 'A magnified view of the respiratory part of the lung, from the last conducting airway to the alveolar sacs, with the blood supply on the alveolar walls.',
 'credit': DRAWN, 'drawn': True,
}

BARRIER = {
 'name': 'Blood–air barrier (magnified)', 'short': 'Barrier', 'parent': 'lungs', 'model': 'organs/blood-air-barrier.glb?v=1', 'cut': False,
 'scaleNote': 'Magnified about ×10,000 · the barrier is only about 0.2–0.6 µm thick',
 'tagline': 'Layers between alveolar air and blood',
 'magnify': [], 'planes': [{'id': 'across', 'name': 'Cross-section', 'type': 'axis', 'normal': [0, 0, 1], 'through': [0, 0, 0], 'toward': [0, 0, 1], 'up': [0, 1, 0]}],
 'steps': [
  {'name': 'The layers', 'text': 'Oxygen crosses, from air to blood: surfactant film → type I alveolar cell → fused basement membrane → capillary endothelial cell → plasma → red blood cell. Layers are drawn 2–3 times thicker than life so each can be seen.', 'cut': True, 'plane': 0},
  {'name': 'Cells of the alveolar wall', 'text': 'Type I cells cover about 95% of the surface and form the thin barrier. Type II cells make surfactant, stored in lamellar bodies, and replace type I cells after injury. Macrophages clear dust and microbes.', 'cut': True, 'plane': 0, 'view': {'dir': [0.5, 0.45, 1], 'up': [0, 1, 0]}},
 ],
 'groups': [
  {'name': 'Air side', 'parts': ['surfactant', 'type-1-pneumocyte', 'type-2-pneumocyte', 'lamellar-bodies', 'alveolar-macrophage']},
  {'name': 'Barrier', 'parts': ['basement-membrane', 'interstitium', 'endothelium']},
  {'name': 'Blood side', 'parts': ['capillary-lumen', 'red-blood-cell']},
 ],
 'parts': {
  'surfactant': P('Surfactant film', 'Thin layer of phospholipid (mainly dipalmitoylphosphatidylcholine) and proteins that lowers surface tension so alveoli do not collapse. Lack of it in premature babies causes respiratory distress syndrome.', None, None, None, None, 3, 'Surfactant'),
  'type-1-pneumocyte': P('Type I alveolar cell', 'Very flat cell covering most of the alveolar surface; its thin cytoplasm is the air side of the barrier.', None, None, None, None, 3, 'Type I cell'),
  'basement-membrane': P('Fused basement membrane', 'The basement membranes of the type I cell and the endothelial cell joined into one, forming the thinnest part of the barrier.', None, None, None, None, 3, 'Basement membrane'),
  'interstitium': P('Interstitium (thick side)', 'Where the basement membranes are not fused, a little connective tissue with elastic fibres lies between them; fluid collects here first in pulmonary oedema.', None, None, None, None, 1, 'Interstitium'),
  'endothelium': P('Capillary endothelium', 'Thin, non-fenestrated endothelial cell lining the capillary: the blood side of the barrier.', None, None, None, None, 3, 'Endothelium'),
  'capillary-lumen': P('Capillary lumen (plasma)', 'Inside of the capillary, about 8 µm wide, so red cells pass in single file.', None, None, None, None, 2, 'Plasma'),
  'red-blood-cell': P('Red blood cell', 'Biconcave disc about 7.5 µm across, carrying oxygen on haemoglobin; it squeezes through the capillary close to the wall.', None, None, None, None, 3, 'Red cell'),
  'type-2-pneumocyte': P('Type II alveolar cell', 'Rounded cell at the corners of alveoli. Makes and stores surfactant and divides to replace type I cells.', None, None, None, None, 3, 'Type II cell'),
  'lamellar-bodies': P('Lamellar bodies', 'Layered granules in type II cells that store surfactant before it is released onto the alveolar surface.', None, None, None, None, 2),
  'alveolar-macrophage': P('Alveolar macrophage (dust cell)', 'Wandering phagocyte on the alveolar surface that engulfs dust, microbes and old surfactant.', None, None, None, None, 2, 'Macrophage'),
 },
 'supply': {'arterial': 'Deoxygenated blood in the alveolar capillary (from the pulmonary artery).', 'venous': 'Oxygenated blood leaves through pulmonary venules.', 'nerve': 'None at this level.', 'lymph': 'Interstitial fluid drains away from the alveolar walls to lymphatics around the respiratory bronchioles.'},
 'about': 'The blood–air barrier where oxygen and carbon dioxide diffuse. Total thickness is about 0.2–0.6 µm; the drawing exaggerates the layers so they can be seen and tapped.',
 'credit': DRAWN, 'drawn': True,
}
