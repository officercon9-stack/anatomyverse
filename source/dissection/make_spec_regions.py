#!/usr/bin/env python3
"""Write the build rules of the regional dissections into organs.spec.json from their content files,
so each structure is listed once (in the content file) and the spec cannot drift from it."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_upper_limb import spec_upper_limb
from content_lower_limb import spec_lower_limb
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'organs.spec.json')
spec = json.load(open(p))
spec['upper-limb'] = spec_upper_limb()
json.dump(spec, open(p, 'w'), indent=1, ensure_ascii=False)
spec['lower-limb'] = spec_lower_limb()
json.dump(spec, open(p, 'w'), indent=1, ensure_ascii=False)
print('lower-limb:', len(spec['lower-limb']['parts']), 'part rules')
print('upper-limb:', len(spec['upper-limb']['parts']), 'part rules')
