#!/usr/bin/env python3
"""One-switch rollback for an overlay asset. Default asset: the HuBMAP ejaculatory duct (Stage 2).
Optional 3rd argument: asset id, e.g. zanatomy-cord-vessels-nerve (Stage 3).
  python3 source/duct_switch.py . off   # stop loading the duct model (record stays, shows 'No 3D object')
  python3 source/duct_switch.py . on    # load it again
  python3 source/duct_switch.py . status
After on/off run: python3 source/bump.py . <new-suffix> <manifest chunk name>  and bump the sw.js version.
Only the overlay line is touched; the asset entry, model files, records and everything else stay."""
import glob, sys
root, mode = sys.argv[1], sys.argv[2]
asset = sys.argv[3] if len(sys.argv) > 3 else "hubmap-ejaculatory-duct"
f = glob.glob(root + "/assets/assetManifest-*.js")[0]
s = open(f, encoding="utf-8").read()
ov = "{assetId:`%s`,replacesParts:[]}," % asset
anchor = "{assetId:`zanatomy-oral`,replacesParts:[]}"
assert s.count(anchor) == 1
on = ov in s
if mode == "status":
    print("duct overlay is", "ON" if on else "OFF")
elif mode == "off" and on:
    open(f, "w", encoding="utf-8").write(s.replace(ov, "")); print("OFF")
elif mode == "on" and not on:
    open(f, "w", encoding="utf-8").write(s.replace(anchor, ov + anchor)); print("ON")
else:
    print("already", "ON" if on else "OFF")
