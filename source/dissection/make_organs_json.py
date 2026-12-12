#!/usr/bin/env python3
"""Write dissection/organs.json from the content files. Every entry stays pending expert review."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_kidney_heart import KIDNEY, HEART
from content_brain_eye import BRAIN, EYE
REVIEW = 'Descriptions and supply notes were written from standard anatomy texts and are pending expert review. Use them for study alongside your textbook.'
organs = {'kidney': KIDNEY, 'heart': HEART, 'brain': BRAIN, 'eye': EYE}
for o in organs.values():
    o['review'] = REVIEW
    o['reviewStatus'] = 'pending-expert-review'
    for g in o['groups']:
        for pid in g['parts']:
            assert pid in o['parts'], (o['name'], pid)
data = {'version': 1, 'intro': 'Cut organs open in 3D, as in an atlas. Every part is named, with its blood, nerve and lymph supply.', 'organs': organs}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'dissection', 'organs.json')
json.dump(data, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
print('wrote', os.path.relpath(out), os.path.getsize(out), 'bytes')
