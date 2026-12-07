import bpy, re, json
bpy.ops.wm.open_mainfile(filepath='/home/claude/work/male/zz/Z-Anatomy/Startup.blend')
pat = re.compile(r'uter|ovar|fallop|tube|vagin|cervix|cervical os|clitor|labi|vulv|mons|vestib|bartholin|skene|hymen|perine|fimbri|infundib|ampull|isthm|endometr|myometr|perimetr|broad|round lig|uterosac|cardinal|suspensory|paraurethral|bulb|prepuce|hood|pelvic fl|levator|coccyg|pubo|iliococ|rectum|urethra|bladder|mesosalp|mesovar|parametr|fornix|rectouterine|vesicouterine|sphincter|transvers|ischiocav|corpus|frenulum|glans|crus|crura|gland', re.I)
rows = []
for o in bpy.data.objects:
    if pat.search(o.name):
        if o.type == 'MESH':
            n = len(o.data.vertices)
        elif o.type == 'CURVE':
            n = len(o.data.splines)
        else:
            n = 0
        cols = [c.name for c in o.users_collection]
        rows.append((o.name, o.type, n, cols[:1]))
rows.sort()
json.dump(rows, open('/home/claude/work/s4/zscan_f.json', 'w'))
for r in rows:
    print(r)
print(len(rows))
