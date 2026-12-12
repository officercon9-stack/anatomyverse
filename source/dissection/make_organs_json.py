#!/usr/bin/env python3
"""Write dissection/organs.json from the content files. Every entry stays pending expert review."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_kidney_heart import KIDNEY, HEART
from content_brain_eye import BRAIN, EYE
from content_lungs import LUNGS
from content_micro_lung import ALVEOLI, BARRIER
from content_larynx import LARYNX, VOCAL_FOLD
from content_stomach import STOMACH, STOMACH_WALL, GASTRIC_GLAND
from content_liver import LIVER, LOBULE, PANCREAS_HIST
from content_intestines import INTESTINES, INTESTINAL_WALL, VILLUS, COLON_SEG
from content_bladder import BLADDER
from content_male import MALE
from content_female import FEMALE
from content_upper_limb import UPPER_LIMB
from content_lower_limb import LOWER_LIMB
from content_repro_micro import TESTIS_SECTION, SEMINIFEROUS, OVARY_SECTION, URINARY_WALL
REVIEW = 'Descriptions and supply notes were written from standard anatomy texts and are pending expert review. Use them for study alongside your textbook.'
organs = {'kidney': KIDNEY, 'heart': HEART, 'brain': BRAIN, 'eye': EYE, 'lungs': LUNGS, 'alveoli': ALVEOLI, 'blood-air-barrier': BARRIER, 'larynx': LARYNX, 'vocal-fold-layers': VOCAL_FOLD, 'stomach': STOMACH, 'stomach-wall': STOMACH_WALL, 'gastric-gland': GASTRIC_GLAND, 'liver': LIVER, 'hepatic-lobule': LOBULE, 'pancreas-histology': PANCREAS_HIST, 'intestines': INTESTINES, 'intestinal-wall': INTESTINAL_WALL, 'villus': VILLUS, 'colon-segment': COLON_SEG, 'bladder': BLADDER, 'male-reproductive': MALE, 'female-reproductive': FEMALE, 'testis-section': TESTIS_SECTION, 'seminiferous-tubule': SEMINIFEROUS, 'ovary-section': OVARY_SECTION, 'urinary-wall': URINARY_WALL, 'upper-limb': UPPER_LIMB, 'lower-limb': LOWER_LIMB}
for o in organs.values():
    o['review'] = REVIEW
    o['reviewStatus'] = 'pending-expert-review'
    for g in o['groups']:
        for pid in g['parts']:
            assert pid in o['parts'], (o['name'], pid)
    for st in o.get('steps', []):
        for pid in st.get('hide', []) + st.get('ghost', []) + st.get('show', []):
            assert pid in o['parts'], (o['name'], 'step', pid)
# Catalogue sections, in curriculum order. Each top-level entry names its section in SYSTEM.
SECTIONS = [
    ('regions', 'Regions'), ('musculoskeletal', 'Bones, joints and muscles'), ('nervous', 'Nervous system and senses'),
    ('cardiorespiratory', 'Heart, lungs and airway'), ('digestive', 'Digestive system'), ('urogenital', 'Urinary and reproductive'),
    ('integumentary', 'Skin'), ('endocrine', 'Endocrine glands'), ('lymphatic', 'Lymphatic and immune system'),
]
SYSTEM = {'kidney': 'urogenital', 'heart': 'cardiorespiratory', 'brain': 'nervous', 'eye': 'nervous', 'lungs': 'cardiorespiratory',
          'larynx': 'cardiorespiratory', 'stomach': 'digestive', 'liver': 'digestive', 'intestines': 'digestive', 'bladder': 'urogenital',
          'male-reproductive': 'urogenital', 'female-reproductive': 'urogenital', 'upper-limb': 'regions', 'lower-limb': 'regions'}
for k, o in organs.items():
    if not o.get('parent'):
        assert k in SYSTEM, ('no catalogue section', k)
        o['system'] = SYSTEM[k]
data = {'version': 1, 'sections': [{'id': a, 'name': b} for a, b in SECTIONS if any(SYSTEM.get(k) == a for k in organs)], 'intro': 'Organs and body regions opened in 3D, as in an atlas. Every part is named, with its blood, nerve and lymph supply.', 'organs': organs}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'dissection', 'organs.json')
json.dump(data, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
print('wrote', os.path.relpath(out), os.path.getsize(out), 'bytes')
