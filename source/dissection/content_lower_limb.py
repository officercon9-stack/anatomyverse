# Dissection content: right lower limb, a regional dissection from skin to bone.
# Written from standard anatomy texts (origin, insertion, action, nerve and artery as usually taught); pending expert review.
# MUSCLES drives both the content and the build rules (spec_lower_limb), so a muscle is listed once.
from content_kidney_heart import P

# id, display name, mesh (BodyParts3D name in anatomyverse-limbs.glb), region, layer, origin, insertion, action, nerve, artery
MUSCLES = [
 ('gluteus-maximus', 'Gluteus maximus', 'gluteus-maximus', 'gluteal', 's', 'Outer ilium behind the posterior gluteal line, back of the sacrum and coccyx, sacrotuberous ligament', 'Iliotibial tract and gluteal tuberosity of the femur', 'Extends and laterally rotates the hip: rising from sitting, climbing stairs, running', 'Inferior gluteal nerve (L5–S2)', 'Superior and inferior gluteal arteries'),
 ('gluteus-medius', 'Gluteus medius', 'gluteus-medius', 'gluteal', 's', 'Outer ilium between the anterior and posterior gluteal lines', 'Lateral surface of the greater trochanter', 'Abducts and medially rotates the hip; keeps the pelvis level when the other foot is off the ground (weak: Trendelenburg sign)', 'Superior gluteal nerve (L4–S1)', 'Superior gluteal artery'),
 ('gluteus-minimus', 'Gluteus minimus', 'gluteus-minimus', 'gluteal', 'd', 'Outer ilium between the anterior and inferior gluteal lines', 'Front of the greater trochanter', 'Abducts and medially rotates the hip, with gluteus medius', 'Superior gluteal nerve (L4–S1)', 'Superior gluteal artery'),
 ('tensor-fasciae-latae', 'Tensor fasciae latae', 'tensor-fasciae-latae', 'gluteal', 's', 'Anterior superior iliac spine and front of the iliac crest', 'Iliotibial tract', 'Abducts and medially rotates the hip and steadies the extended knee through the iliotibial tract', 'Superior gluteal nerve (L4–S1)', 'Superior gluteal and lateral circumflex femoral arteries'),
 ('piriformis', 'Piriformis', 'piriformis', 'gluteal', 'd', 'Front of the sacrum (S2–S4)', 'Top of the greater trochanter', 'Laterally rotates the extended hip; the key landmark of the gluteal region (vessels and nerves are named above or below it)', 'Nerve to piriformis (S1–S2)', 'Superior and inferior gluteal arteries'),
 ('gemellus-superior', 'Superior gemellus', 'gemellus-superior', 'gluteal', 'd', 'Ischial spine', 'Obturator internus tendon to the greater trochanter', 'Laterally rotates the hip', 'Nerve to obturator internus (L5–S2)', 'Inferior gluteal artery'),
 ('obturator-internus', 'Obturator internus', 'obturator-internus', 'gluteal', 'd', 'Inner surface of the obturator membrane and surrounding bone', 'Medial surface of the greater trochanter, after turning round the lesser sciatic notch', 'Laterally rotates the hip and steadies the femoral head', 'Nerve to obturator internus (L5–S2)', 'Internal pudendal and obturator arteries'),
 ('gemellus-inferior', 'Inferior gemellus', 'gemellus-inferior', 'gluteal', 'd', 'Ischial tuberosity', 'Obturator internus tendon to the greater trochanter', 'Laterally rotates the hip', 'Nerve to quadratus femoris (L4–S1)', 'Medial circumflex femoral artery'),
 ('quadratus-femoris', 'Quadratus femoris', 'quadratus-femoris', 'gluteal', 'd', 'Lateral border of the ischial tuberosity', 'Quadrate tubercle on the intertrochanteric crest', 'Laterally rotates the hip', 'Nerve to quadratus femoris (L4–S1)', 'Medial circumflex femoral artery'),
 ('obturator-externus', 'Obturator externus', 'obturator-externus', 'gluteal', 'd', 'Outer surface of the obturator membrane and surrounding bone', 'Trochanteric fossa of the femur', 'Laterally rotates the hip', 'Obturator nerve (L3–L4)', 'Obturator and medial circumflex femoral arteries'),
 ('psoas-major', 'Psoas major', 'psoas-major', 'hip', 'd', 'Bodies, discs and transverse processes of T12–L5', 'Lesser trochanter (with iliacus, as iliopsoas)', 'Main flexor of the hip; flexes the trunk when the legs are fixed (sitting up)', 'Ventral rami of L1–L3', 'Lumbar arteries'),
 ('iliacus', 'Iliacus', 'iliacus', 'hip', 'd', 'Iliac fossa', 'Lesser trochanter, with the psoas tendon', 'Flexes the hip with psoas major', 'Femoral nerve (L2–L3)', 'Iliolumbar artery'),
 ('sartorius', 'Sartorius', 'sartorius', 'anterior-thigh', 's', 'Anterior superior iliac spine', 'Upper medial tibia (pes anserinus)', 'Flexes, abducts and laterally rotates the hip and flexes the knee (the cross-legged position); the roof of the adductor canal', 'Femoral nerve (L2–L3)', 'Muscular branches of the femoral artery'),
 ('rectus-femoris', 'Rectus femoris', 'rectus-femoris', 'anterior-thigh', 's', 'Anterior inferior iliac spine and the ilium above the acetabulum', 'Patella, then the tibial tuberosity through the patellar ligament', 'Extends the knee and flexes the hip (kicking)', 'Femoral nerve (L2–L4)', 'Lateral circumflex femoral artery'),
 ('vastus-lateralis', 'Vastus lateralis', 'vastus-lateralis', 'anterior-thigh', 's', 'Greater trochanter and lateral lip of the linea aspera', 'Lateral patella and quadriceps tendon', 'Extends the knee; a common site for intramuscular injection', 'Femoral nerve (L2–L4)', 'Lateral circumflex femoral artery'),
 ('vastus-medialis', 'Vastus medialis', 'vastus-medialis', 'anterior-thigh', 's', 'Intertrochanteric line and medial lip of the linea aspera', 'Medial patella and quadriceps tendon', 'Extends the knee; its lowest fibres keep the patella from slipping laterally', 'Femoral nerve (L2–L4)', 'Femoral artery'),
 ('vastus-intermedius', 'Vastus intermedius', 'vastus-intermedius', 'anterior-thigh', 'd', 'Front and lateral surface of the femoral shaft', 'Deep surface of the quadriceps tendon', 'Extends the knee', 'Femoral nerve (L2–L4)', 'Lateral circumflex femoral artery'),
 ('pectineus', 'Pectineus', 'pectineus', 'medial-thigh', 's', 'Pectineal line of the superior pubic ramus', 'Pectineal line of the femur', 'Adducts and flexes the hip; floor of the femoral triangle', 'Femoral nerve, sometimes the obturator nerve (L2–L3)', 'Medial circumflex femoral artery'),
 ('adductor-longus', 'Adductor longus', 'adductor-longus', 'medial-thigh', 's', 'Body of the pubis below the pubic crest', 'Middle third of the linea aspera', 'Adducts the hip; its medial border bounds the femoral triangle (groin strain)', 'Obturator nerve (L2–L4)', 'Profunda femoris artery'),
 ('adductor-brevis', 'Adductor brevis', 'adductor-brevis', 'medial-thigh', 'd', 'Body and inferior ramus of the pubis', 'Upper linea aspera', 'Adducts the hip', 'Obturator nerve (L2–L4)', 'Profunda femoris artery'),
 ('adductor-magnus', 'Adductor magnus', 'adductor-magnus', 'medial-thigh', 'd', 'Inferior pubic ramus, ischial ramus and ischial tuberosity', 'Linea aspera and adductor tubercle; a gap (adductor hiatus) lets the femoral vessels into the popliteal fossa', 'Adducts the hip; the hamstring part extends it', 'Adductor part: obturator nerve; hamstring part: tibial part of the sciatic nerve (L2–L4)', 'Profunda femoris and obturator arteries'),
 ('gracilis', 'Gracilis', 'gracilis', 'medial-thigh', 's', 'Body and inferior ramus of the pubis', 'Upper medial tibia (pes anserinus)', 'Adducts the hip and flexes the knee; used as a tendon graft', 'Obturator nerve (L2–L3)', 'Profunda femoris artery'),
 ('biceps-femoris', 'Biceps femoris', 'biceps-femoris', 'posterior-thigh', 's', 'Long head: ischial tuberosity; short head: linea aspera', 'Head of the fibula', 'Flexes the knee, extends the hip (long head) and laterally rotates the bent knee', 'Long head: tibial part of the sciatic nerve; short head: common fibular part (L5–S2)', 'Perforating branches of the profunda femoris artery'),
 ('semitendinosus', 'Semitendinosus', 'semitendinosus', 'posterior-thigh', 's', 'Ischial tuberosity', 'Upper medial tibia (pes anserinus)', 'Flexes the knee and extends the hip; used as a graft for cruciate repair', 'Tibial part of the sciatic nerve (L5–S2)', 'Perforating branches of the profunda femoris artery'),
 ('semimembranosus', 'Semimembranosus', 'semimembranosus', 'posterior-thigh', 'd', 'Ischial tuberosity', 'Back of the medial tibial condyle; expansions form the oblique popliteal ligament', 'Flexes the knee and extends the hip', 'Tibial part of the sciatic nerve (L5–S2)', 'Perforating branches of the profunda femoris artery'),
 ('tibialis-anterior', 'Tibialis anterior', 'tibialis-anterior', 'anterior-leg', 's', 'Lateral surface of the tibia and the interosseous membrane', 'Medial cuneiform and base of the 1st metatarsal', 'Dorsiflexes and inverts the foot (weak: foot drop)', 'Deep fibular nerve (L4–L5)', 'Anterior tibial artery'),
 ('extensor-digitorum-longus', 'Extensor digitorum longus', 'extensor-digitorum-longus', 'anterior-leg', 's', 'Lateral tibial condyle, front of the fibula and interosseous membrane', 'Extensor expansions of toes 2–5', 'Extends the toes and dorsiflexes the foot', 'Deep fibular nerve (L5–S1)', 'Anterior tibial artery'),
 ('extensor-hallucis-longus', 'Extensor hallucis longus', 'extensor-hallucis-longus', 'anterior-leg', 'd', 'Middle of the front of the fibula and interosseous membrane', 'Base of the distal phalanx of the great toe', 'Extends the great toe and dorsiflexes the foot (tests the L5 root)', 'Deep fibular nerve (L5)', 'Anterior tibial artery'),
 ('fibularis-tertius', 'Fibularis tertius', 'fibularis-tertius', 'anterior-leg', 's', 'Lower front of the fibula', 'Back of the base of the 5th metatarsal', 'Dorsiflexes and everts the foot', 'Deep fibular nerve (L5–S1)', 'Anterior tibial artery'),
 ('fibularis-longus', 'Fibularis longus', 'fibularis-longus', 'lateral-leg', 's', 'Head and upper lateral fibula', 'Medial cuneiform and base of the 1st metatarsal, after crossing the sole', 'Everts and plantarflexes the foot; supports the arches', 'Superficial fibular nerve (L5–S2)', 'Fibular and anterior tibial arteries'),
 ('fibularis-brevis', 'Fibularis brevis', 'fibularis-brevis', 'lateral-leg', 'd', 'Lower lateral fibula', 'Tuberosity of the 5th metatarsal (avulsed in inversion injuries)', 'Everts the foot', 'Superficial fibular nerve (L5–S2)', 'Fibular artery'),
 ('gastrocnemius', 'Gastrocnemius', 'gastrocnemius', 'posterior-leg', 's', 'Medial and lateral femoral condyles (two heads)', 'Calcaneus through the calcaneal tendon', 'Plantarflexes the foot (push-off, standing on tiptoe) and flexes the knee', 'Tibial nerve (S1–S2)', 'Sural branches of the popliteal artery'),
 ('soleus', 'Soleus', 'soleus', 'posterior-leg', 's', 'Soleal line of the tibia and upper back of the fibula', 'Calcaneus through the calcaneal tendon', 'Plantarflexes the foot and steadies the leg in standing; its veins form the main calf muscle pump', 'Tibial nerve (S1–S2)', 'Posterior tibial, fibular and sural arteries'),
 ('plantaris', 'Plantaris', 'plantaris', 'posterior-leg', 'd', 'Lateral supracondylar line of the femur', 'Calcaneus beside the calcaneal tendon (long thin tendon)', 'Weak plantarflexor and knee flexor; often used as a tendon graft', 'Tibial nerve (S1–S2)', 'Sural arteries'),
 ('popliteus', 'Popliteus', 'popliteus', 'posterior-leg', 'd', 'Lateral femoral condyle and lateral meniscus', 'Back of the tibia above the soleal line', 'Unlocks the extended knee by rotating the femur laterally on the tibia', 'Tibial nerve (L4–S1)', 'Inferior genicular arteries'),
 ('tibialis-posterior', 'Tibialis posterior', 'tibialis-posterior', 'posterior-leg', 'd', 'Back of the tibia, fibula and interosseous membrane', 'Navicular tuberosity, cuneiforms and bases of metatarsals 2–4', 'Inverts and plantarflexes the foot; main support of the medial arch (failure: acquired flat foot)', 'Tibial nerve (L4–L5)', 'Posterior tibial artery'),
 ('flexor-digitorum-longus', 'Flexor digitorum longus', 'flexor-digitorum-longus', 'posterior-leg', 'd', 'Back of the tibia below the soleal line', 'Bases of the distal phalanges of toes 2–5', 'Flexes the toes and plantarflexes the foot', 'Tibial nerve (S2–S3)', 'Posterior tibial artery'),
 ('flexor-hallucis-longus', 'Flexor hallucis longus', 'flexor-hallucis-longus', 'posterior-leg', 'd', 'Lower two-thirds of the back of the fibula', 'Base of the distal phalanx of the great toe', 'Flexes the great toe for push-off; its tendon grooves the talus and runs under the sustentaculum tali', 'Tibial nerve (S2–S3)', 'Fibular artery'),
 ('extensor-digitorum-brevis', 'Extensor digitorum brevis', 'extensor-digitorum-brevis', 'foot', 's', 'Upper surface of the calcaneus', 'Long extensor tendons of toes 1–4 (the part to the great toe is extensor hallucis brevis)', 'Extends the toes', 'Deep fibular nerve (S1–S2)', 'Lateral tarsal branch of the dorsalis pedis artery'),
 ('abductor-hallucis', 'Abductor hallucis', 'abductor-hallucis', 'foot', 's', 'Medial calcaneal tuberosity and flexor retinaculum', 'Medial base of the proximal phalanx of the great toe', 'Abducts the great toe; supports the medial arch (first layer of the sole)', 'Medial plantar nerve (S1–S2)', 'Medial plantar artery'),
 ('flexor-digitorum-brevis', 'Flexor digitorum brevis', 'flexor-digitorum-brevis', 'foot', 's', 'Medial calcaneal tuberosity and plantar aponeurosis', 'Middle phalanges of toes 2–5', 'Flexes the toes (first layer of the sole)', 'Medial plantar nerve (S1–S2)', 'Medial and lateral plantar arteries'),
 ('abductor-digiti-minimi-foot', 'Abductor digiti minimi (foot)', 'abductor-digiti-minimi-foot', 'foot', 's', 'Calcaneal tuberosity', 'Lateral base of the proximal phalanx of the 5th toe', 'Abducts the little toe (first layer of the sole)', 'Lateral plantar nerve (S2–S3)', 'Lateral plantar artery'),
 ('flexor-accessorius', 'Quadratus plantae', 'flexor-accessorius', 'foot', 'd', 'Medial and lateral sides of the calcaneus', 'Tendon of flexor digitorum longus', 'Straightens the oblique pull of the long flexor tendons (second layer)', 'Lateral plantar nerve (S2–S3)', 'Lateral plantar artery'),
 ('lumbricals-foot', 'Lumbricals (foot)', 'lumbricals-foot', 'foot', 'd', 'Tendons of flexor digitorum longus', 'Extensor expansions of toes 2–5', 'Flex the toe knuckles while straightening the toe joints (second layer)', 'First: medial plantar nerve; others: lateral plantar nerve', 'Plantar arch'),
 ('flexor-hallucis-brevis', 'Flexor hallucis brevis', 'flexor-hallucis-brevis', 'foot', 'd', 'Cuboid and lateral cuneiform', 'Both sides of the base of the proximal phalanx of the great toe, through the two sesamoids', 'Flexes the great toe at the knuckle (third layer)', 'Medial plantar nerve (S1–S2)', 'Medial plantar artery'),
 ('adductor-hallucis', 'Adductor hallucis', 'adductor-hallucis', 'foot', 'd', 'Oblique head: bases of metatarsals 2–4; transverse head: ligaments of the 3rd–5th toe knuckles', 'Lateral base of the proximal phalanx of the great toe', 'Adducts the great toe and holds the transverse arch (third layer)', 'Deep branch of the lateral plantar nerve (S2–S3)', 'Plantar arch'),
 ('flexor-digiti-minimi-brevis-foot', 'Flexor digiti minimi brevis (foot)', 'flexor-digiti-minimi-brevis-foot', 'foot', 'd', 'Base of the 5th metatarsal', 'Base of the proximal phalanx of the 5th toe', 'Flexes the little toe (third layer)', 'Lateral plantar nerve (S2–S3)', 'Lateral plantar artery'),
 ('dorsal-interossei-foot', 'Dorsal interossei (foot)', 'dorsal-interossei-foot', 'foot', 'd', 'Adjacent sides of the metatarsals', 'Bases of the proximal phalanges of toes 2–4', 'Abduct the toes from the line of the 2nd toe (fourth layer)', 'Lateral plantar nerve (S2–S3)', 'Dorsal metatarsal arteries and plantar arch'),
]
REGION_NAME = {'gluteal': 'Muscles: gluteal region', 'hip': 'Muscles: hip flexors', 'anterior-thigh': 'Muscles: front of thigh', 'medial-thigh': 'Muscles: medial thigh (adductors)',
               'posterior-thigh': 'Muscles: back of thigh (hamstrings)', 'anterior-leg': 'Muscles: front of leg', 'lateral-leg': 'Muscles: lateral leg', 'posterior-leg': 'Muscles: back of leg (calf)', 'foot': 'Muscles: foot'}
REGION_COLOR = {'gluteal': '#b8574e', 'hip': '#b0524a', 'anterior-thigh': '#c4655a', 'medial-thigh': '#c25b52', 'posterior-thigh': '#b4544c', 'anterior-leg': '#c9705f', 'lateral-leg': '#bf6457', 'posterior-leg': '#b85a50', 'foot': '#cf7d6a'}
TENDONS = ['gluteus-maximus', 'gluteus-medius', 'gluteus-minimus', 'tensor-fasciae-latae', 'piriformis', 'obturator-internus', 'gemellus-inferior', 'psoas-major', 'sartorius', 'vastus-lateralis', 'vastus-intermedius',
           'adductor-longus', 'adductor-brevis', 'adductor-magnus', 'gracilis', 'biceps-femoris', 'semitendinosus', 'semimembranosus', 'fibularis-longus', 'soleus', 'plantaris', 'popliteus', 'tibialis-posterior',
           'extensor-digitorum-brevis', 'flexor-digitorum-brevis', 'lumbricals-foot', 'flexor-hallucis-brevis', 'adductor-hallucis', 'flexor-digiti-minimi-brevis-foot', 'dorsal-interossei-foot']
TARSALS = ['calcaneus', 'talus', 'navicular', 'cuboid', 'medial-cuneiform', 'intermediate-cuneiform', 'lateral-cuneiform']
TARSAL_TEXT = {
 'calcaneus': 'Heel bone, the largest tarsal; carries the calcaneal tendon behind and the sustentaculum tali medially under the talus.',
 'talus': 'Sits in the ankle mortise between the malleoli and carries the whole body weight to the foot; no muscle attaches to it, and its blood enters mainly from the front, so neck fractures can kill its body.',
 'navicular': 'Boat-shaped bone in front of the talus on the medial side; its tuberosity receives tibialis posterior and marks the top of the medial arch.',
 'cuboid': 'Lateral bone in front of the calcaneus, grooved underneath by the fibularis longus tendon.',
 'medial-cuneiform': 'Largest cuneiform, behind the great toe metatarsal; receives tibialis anterior and fibularis longus.',
 'intermediate-cuneiform': 'Smallest cuneiform, behind the 2nd metatarsal, which is locked in between the cuneiforms.',
 'lateral-cuneiform': 'Cuneiform behind the 3rd metatarsal, beside the cuboid.',
}
BONE_A = 'Nutrient arteries from the neighbouring artery; periosteal branches from muscular arteries'


def build():
    parts, byreg = {}, {}
    for (pid, name, mesh, reg, layer, o, ins, act, nerve, art) in MUSCLES:
        parts[pid] = P(name, f'Origin: {o}. Insertion: {ins}. Action: {act}.', art, None, nerve, None, 3 if layer == 's' else 2)
        byreg.setdefault(reg, []).append(pid)
    names = {m[0]: (m[1], m[6]) for m in MUSCLES}
    tend = []
    for t in TENDONS:
        nm, ins = names[t]
        parts['t-' + t] = P(f'{nm} tendon', f'Tendon or aponeurosis of {nm}, attaching to: {ins[0].lower() + ins[1:]}.', None, None, None, None, 1, f'{nm} tendon')
        tend.append('t-' + t)
    parts['calcaneal-tendon'] = P('Calcaneal (Achilles) tendon', 'Common tendon of gastrocnemius and soleus (triceps surae) to the back of the calcaneus, the thickest tendon in the body; tapping it tests the S1 reflex. It ruptures 2–6 cm above its insertion.', 'Posterior tibial and fibular arteries (poor in the middle third)', None, 'Tibial nerve; sural nerve to the overlying skin', None, 3, 'Calcaneal tendon')
    tend.insert(0, 'calcaneal-tendon')
    B = {
     'hip-bone': P('Hip bone', 'Ilium, ischium and pubis fused at the acetabulum; joins the sacrum behind (sacroiliac joint) and its partner in front (pubic symphysis) to form the pelvic girdle.', 'Iliolumbar, obturator, superior and inferior gluteal arteries', None, None, None, 3),
     'femur': P('Femur', 'Longest and strongest bone: head, neck, greater and lesser trochanters, a shaft with the linea aspera behind, and the condyles at the knee. Neck fractures in older people can cut off the blood to the head, which comes mainly from the medial circumflex femoral artery.', 'Medial and lateral circumflex femoral and perforating arteries; artery of the ligament of the head (small)', None, None, None, 3),
     'patella': P('Patella', 'Largest sesamoid bone, in the quadriceps tendon; increases the leverage of the quadriceps and glides in the patellar groove of the femur.', 'Genicular anastomosis', None, None, None, 3),
     'tibia': P('Tibia', 'Weight-bearing bone of the leg, with the tibial plateau above, the tibial tuberosity in front, a subcutaneous medial surface (shin) and the medial malleolus at the ankle. Open fractures are common because the shin has no muscle cover.', BONE_A, None, None, None, 3),
     'fibula': P('Fibula', 'Thin lateral bone of the leg for muscle attachment, bearing little weight; its lower end forms the lateral malleolus of the ankle. The common fibular nerve winds round its neck, where it is easily injured.', BONE_A, None, None, None, 2),
     'metatarsals': P('Metatarsals', 'Five long bones of the foot; stress (march) fractures usually affect the 2nd and 3rd.', 'Dorsal and plantar metatarsal arteries', None, None, None, 2),
     'toe-phalanges': P('Phalanges of the toes', 'Two in the great toe, three in each of the others.', 'Digital arteries', None, None, None, 1, 'Phalanges'),
     'sesamoids': P('Sesamoid bones of the great toe', 'Two small bones in the flexor hallucis brevis tendons under the 1st metatarsal head, taking weight at push-off.', None, None, None, None, 1, 'Sesamoids'),
    }
    for t in TARSALS:
        B[t] = P(t.replace('-', ' ').capitalize(), TARSAL_TEXT[t], 'Dorsalis pedis and plantar arteries', None, None, None, 2 if t in ('calcaneus', 'talus', 'navicular') else 1)
    parts.update(B)
    J = {
     'acetabular-labrum': P('Acetabular labrum', 'Fibrocartilage ring deepening the acetabulum and gripping the femoral head beyond its equator; bridged below by the transverse acetabular ligament.', None, None, None, None, 2),
     'transverse-acetabular-ligament': P('Transverse acetabular ligament', 'Bridges the acetabular notch; vessels to the head of the femur pass under it.', None, None, None, None, 1, 'Transverse acetabular lig.'),
     'obturator-membrane': P('Obturator membrane', 'Sheet closing the obturator foramen, leaving a canal at the top for the obturator nerve and vessels.', None, None, None, None, 1),
     'pelvic-ligaments': P('Sacroiliac and sacrotuberous ligaments', 'Anterior and posterior sacroiliac ligaments bind the sacrum to the ilium; the sacrotuberous ligament runs from the sacrum to the ischial tuberosity, bounding the sciatic foramina.', None, None, None, None, 1, 'Sacroiliac ligaments'),
     'inguinal-ligament': P('Inguinal ligament', 'Lower edge of the external oblique aponeurosis from the anterior superior iliac spine to the pubic tubercle; the femoral vessels pass under its midpoint into the thigh.', None, None, None, None, 2),
     'iliotibial-tract': P('Iliotibial tract', 'Thickened band of the fascia lata from the iliac crest to the lateral tibial condyle, receiving gluteus maximus and tensor fasciae latae; friction over the lateral femoral condyle causes runner’s knee.', None, None, None, None, 2),
     'knee-capsule': P('Knee joint capsule', 'Capsule of the largest joint in the body, deficient in front where the quadriceps tendon, patella and patellar ligament take its place; strengthened behind by the oblique and arcuate popliteal ligaments.', 'Genicular anastomosis (popliteal artery branches)', None, 'Femoral, obturator and tibial nerves (Hilton’s law)', None, 2, 'Knee capsule'),
     'medial-meniscus': P('Medial meniscus', 'C-shaped fibrocartilage on the medial tibial plateau, fixed to the capsule and the medial collateral ligament, so it is torn more often than the lateral one (with the anterior cruciate and collateral: the “unhappy triad”).', 'Genicular arteries (outer third only, so inner tears heal poorly)', None, None, None, 3),
     'lateral-meniscus': P('Lateral meniscus', 'Nearly circular and more mobile than the medial meniscus; not attached to the lateral collateral ligament.', 'Genicular arteries (outer third)', None, None, None, 3),
     'meniscal-ligaments': P('Transverse and meniscotibial ligaments', 'The transverse ligament joins the front of the two menisci; meniscotibial (coronary) ligaments tie their edges to the tibia.', None, None, None, None, 1, 'Meniscal ligaments'),
     'acl': P('Anterior cruciate ligament', 'From the front of the tibial intercondylar area up and back to the lateral femoral condyle; stops the tibia sliding forward on the femur (anterior drawer and Lachman tests). Torn in pivoting sports.', 'Middle genicular artery', None, None, None, 3, 'ACL'),
     'pcl': P('Posterior cruciate ligament', 'From the back of the tibial intercondylar area up and forward to the medial femoral condyle; stronger than the ACL and stops the tibia sliding back (dashboard injury).', 'Middle genicular artery', None, None, None, 3, 'PCL'),
     'mcl': P('Medial (tibial) collateral ligament', 'Broad band from the medial femoral epicondyle to the tibia, its deep fibres attached to the medial meniscus; resists valgus stress.', None, None, None, None, 3, 'Medial collateral lig.'),
     'lcl': P('Lateral (fibular) collateral ligament', 'Cord from the lateral femoral epicondyle to the head of the fibula, separate from the capsule and meniscus; resists varus stress.', None, None, None, None, 2, 'Lateral collateral lig.'),
     'patellar-ligament': P('Patellar ligament', 'Continuation of the quadriceps tendon from the patella to the tibial tuberosity; tapping it gives the knee jerk (L3–L4).', None, None, None, None, 3),
     'posterior-knee-ligaments': P('Posterior knee ligaments', 'Oblique popliteal ligament (from the semimembranosus tendon), arcuate popliteal and popliteofibular ligaments reinforcing the back of the capsule.', None, None, None, None, 1, 'Posterior knee ligaments'),
     'infrapatellar-fat-pad': P('Infrapatellar fat pad', 'Fat behind the patellar ligament inside the capsule but outside the synovial membrane.', None, None, None, None, 1, 'Infrapatellar fat pad'),
     'tibiofibular-joints': P('Tibiofibular joints', 'Superior tibiofibular joint capsule and the anterior and posterior tibiofibular ligaments of the lower (syndesmosis) joint that hold the ankle mortise together (high ankle sprain).', None, None, None, None, 1, 'Tibiofibular ligaments'),
     'interosseous-membrane-leg': P('Interosseous membrane of the leg', 'Joins the tibia and fibula and separates the front and back muscle compartments.', 'Anterior tibial and fibular arteries', None, None, None, 1, 'Interosseous membrane'),
     'deltoid-ligament': P('Deltoid ligament (tibionavicular part)', 'Strong medial ligament of the ankle from the medial malleolus to the navicular, talus and calcaneus; so strong that the malleolus often breaks before it tears.', None, None, None, None, 2, 'Deltoid ligament'),
     'talocalcaneal-ligament': P('Interosseous talocalcaneal ligament', 'Thick ligament in the sinus tarsi binding the talus to the calcaneus at the subtalar joint (inversion and eversion).', None, None, None, None, 1, 'Talocalcaneal lig.'),
     'long-plantar-ligament': P('Long plantar ligament', 'From the underside of the calcaneus to the cuboid and the bases of the lateral metatarsals; supports the lateral arch.', None, None, None, None, 2),
     'tmt-ligaments': P('Tarsometatarsal ligaments', 'Dorsal and plantar ligaments of the tarsometatarsal (Lisfranc) joints.', None, None, None, None, 1, 'Tarsometatarsal ligaments'),
     'toe-joints': P('Toe joint capsules and ligaments', 'Capsules, collateral ligaments and plantar plates of the metatarsophalangeal and interphalangeal joints of the toes.', 'Digital arteries', None, 'Digital nerves', None, 1, 'Toe joints'),
    }
    parts.update(J)
    BU = {
     'prepatellar-bursae': P('Prepatellar bursae', 'Subcutaneous, subfascial and subtendinous bursae in front of the patella; inflamed by kneeling (housemaid’s knee).', None, None, None, None, 2, 'Prepatellar bursa'),
     'infrapatellar-bursae': P('Infrapatellar bursae', 'Superficial bursae in front of the tibial tuberosity and patellar ligament (clergyman’s knee) and the deep infrapatellar bursa behind the ligament.', None, None, None, None, 1, 'Infrapatellar bursa'),
     'suprapatellar-bursa': P('Suprapatellar bursa', 'Extension of the knee joint cavity up to a hand’s breadth above the patella under the quadriceps; a knee effusion fills it.', None, None, None, None, 2, 'Suprapatellar bursa'),
     'anserine-bursa': P('Anserine bursa', 'Between the pes anserinus (sartorius, gracilis and semitendinosus tendons) and the medial collateral ligament.', None, None, None, None, 1, 'Anserine bursa'),
     'semimembranosus-bursa': P('Semimembranosus bursa', 'Behind the medial knee; with the gastrocnemius bursa it may swell into a popliteal (Baker’s) cyst.', None, None, None, None, 1, 'Semimembranosus bursa'),
     'gastrocnemius-bursae': P('Subtendinous bursae of gastrocnemius', 'Under the medial and lateral heads of gastrocnemius; the medial one usually opens into the joint.', None, None, None, None, 1, 'Gastrocnemius bursae'),
     'biceps-femoris-bursae': P('Bursae of biceps femoris', 'Under the biceps tendon at the hip and between it and the lateral collateral ligament.', None, None, None, None, 1, 'Biceps femoris bursae'),
     'trochanteric-bursae': P('Trochanteric bursae', 'Subcutaneous trochanteric bursa and the bursae of gluteus maximus, medius and minimus over the greater trochanter (greater trochanteric pain syndrome).', None, None, None, None, 1, 'Trochanteric bursae'),
     'gluteal-bursae': P('Gluteal and sciatic bursae', 'Intermuscular gluteal bursae and the sciatic bursae of gluteus maximus and obturator internus over the ischium.', None, None, None, None, 1, 'Gluteal bursae'),
     'iliopectineal-bursa': P('Iliopectineal bursa', 'Under the iliopsoas tendon in front of the hip joint, sometimes opening into it.', None, None, None, None, 1, 'Iliopectineal bursa'),
     'calcaneal-bursae': P('Calcaneal bursae', 'Subcutaneous bursa behind the calcaneal tendon and the subtendinous (retrocalcaneal) bursa between the tendon and the calcaneus.', None, None, None, None, 1, 'Calcaneal bursae'),
     'malleolar-bursae': P('Malleolar bursae', 'Subcutaneous bursae over the medial and lateral malleoli.', None, None, None, None, 1, 'Malleolar bursae'),
    }
    parts.update(BU)
    N = {
     'femoral-nerve': P('Femoral nerve', 'From the lumbar plexus (L2–L4); passes under the inguinal ligament lateral to the femoral artery and fans out in the femoral triangle to the front-of-thigh muscles and skin; its saphenous branch continues to the medial leg and foot.', None, None, None, None, 3, 'Femoral n.'),
     'saphenous-nerve': P('Saphenous nerve', 'Longest branch of the femoral nerve; through the adductor canal, then with the great saphenous vein down the medial leg to the medial foot (skin only).', None, None, None, None, 2, 'Saphenous n.'),
     'sciatic-nerve': P('Sciatic nerve', 'Largest nerve in the body (L4–S3); leaves the pelvis below piriformis, runs down the back of the thigh under biceps femoris (hamstrings) and divides above the knee into the tibial and common fibular nerves. Injections are given in the upper outer quadrant of the buttock to avoid it.', None, None, None, None, 3, 'Sciatic n.'),
     'tibial-nerve': P('Tibial nerve', 'Continues straight down through the popliteal fossa and deep calf to the calf muscles, then behind the medial malleolus (tarsal tunnel) to divide into the medial and lateral plantar nerves for the sole.', None, None, None, None, 3, 'Tibial n.'),
     'common-fibular-nerve': P('Common fibular nerve', 'Follows biceps femoris to wind round the neck of the fibula, where it divides into superficial (evertors, skin of the dorsum) and deep (dorsiflexors) branches. Injury at the fibular neck causes foot drop.', None, None, None, None, 3, 'Common fibular n.'),
    }
    parts.update(N)
    V = {
     'common-iliac-artery': P('Common iliac artery', 'From the aortic bifurcation at L4 to the sacroiliac joint, where it divides into the internal (pelvis) and external (limb) iliac arteries.', None, None, None, None, 1, 'Common iliac a.'),
     'external-iliac-artery': P('External iliac artery', 'Along the pelvic brim to the inguinal ligament, where it becomes the femoral artery.', None, None, None, None, 2, 'External iliac a.'),
     'femoral-artery': P('Femoral artery', 'From the midpoint of the inguinal ligament (pulse felt there) down the femoral triangle and adductor canal; gives the profunda femoris, the main supply of the thigh; becomes the popliteal artery at the adductor hiatus.', None, None, None, None, 3, 'Femoral a.'),
     'popliteal-artery': P('Popliteal artery', 'Deepest structure in the popliteal fossa, lying on the femur and knee capsule; gives the genicular arteries and divides at the lower border of popliteus into the anterior and posterior tibial arteries.', None, None, None, None, 3, 'Popliteal a.'),
     'anterior-tibial-artery': P('Anterior tibial artery', 'Passes forward over the interosseous membrane and down the front compartment with the deep fibular nerve; becomes the dorsalis pedis artery (pulse lateral to the extensor hallucis longus tendon).', None, None, None, None, 2, 'Anterior tibial a.'),
     'posterior-tibial-artery': P('Posterior tibial artery', 'Runs down the deep calf with the tibial nerve, gives the fibular artery, and passes behind the medial malleolus (pulse) to divide into the plantar arteries.', None, None, None, None, 2, 'Posterior tibial a.'),
     'iliac-veins': P('Iliac veins', 'External and common iliac veins carrying blood from the limb and pelvis to the inferior vena cava.', None, None, None, None, 1, 'Iliac veins'),
     'femoral-vein': P('Femoral vein', 'Medial to the artery under the inguinal ligament (femoral canal medial to the vein); receives the great saphenous vein and becomes the external iliac vein. A common site for deep vein thrombosis.', None, None, None, None, 2, 'Femoral v.'),
     'great-saphenous-vein': P('Great saphenous vein', 'Longest vein in the body: from the medial end of the dorsal venous arch, in front of the medial malleolus, up the medial leg and thigh to the femoral vein through the saphenous opening. Varicose veins and bypass grafts.', None, None, None, None, 2, 'Great saphenous v.'),
    }
    parts.update(V)
    L = {
     'superficial-inguinal-nodes': P('Superficial inguinal nodes', 'Horizontal and vertical groups below the inguinal ligament; drain the skin of the limb, the lower abdominal wall, buttock, perineum and external genitalia.', None, None, None, None, 2, 'Superficial inguinal nodes'),
     'deep-inguinal-nodes': P('Deep inguinal nodes', 'Medial to the femoral vein, the highest (Cloquet’s) in the femoral canal; receive the superficial nodes and deep lymphatics.', None, None, None, None, 1, 'Deep inguinal nodes'),
     'external-iliac-nodes': P('External iliac nodes', 'Along the external iliac vessels; the next station after the inguinal nodes.', None, None, None, None, 1, 'External iliac nodes'),
     'popliteal-nodes': P('Popliteal nodes', 'In the popliteal fat; drain the lateral foot and leg via the small saphenous vein lymphatics.', None, None, None, None, 1, 'Popliteal nodes'),
     'leg-nodes': P('Anterior and posterior tibial and fibular nodes', 'Small inconstant nodes along the deep vessels of the leg.', None, None, None, None, 1, 'Leg nodes'),
    }
    parts.update(L)
    parts['skin'] = P('Skin of the lower limb', 'Skin and subcutaneous tissue of the right lower limb and buttock. Dermatomes: L1 groin, L2–L3 front of thigh, L4 medial leg, L5 dorsum of foot and great toe, S1 lateral foot and heel, S2 back of thigh.', None, 'Great and small saphenous veins', 'Subcostal, ilioinguinal, genitofemoral, lateral femoral cutaneous, femoral, obturator, saphenous, sural, fibular and plantar nerves', 'Superficial lymphatics follow the great saphenous vein to the superficial inguinal nodes', 2, 'Skin')
    order = ['gluteal', 'hip', 'anterior-thigh', 'medial-thigh', 'posterior-thigh', 'anterior-leg', 'lateral-leg', 'posterior-leg', 'foot']
    G = [{'name': 'Skin', 'parts': ['skin']}] + [{'name': REGION_NAME[r], 'parts': byreg[r]} for r in order]
    G += [{'name': 'Tendons', 'parts': tend}, {'name': 'Nerves', 'parts': list(N)},
          {'name': 'Arteries', 'parts': ['common-iliac-artery', 'external-iliac-artery', 'femoral-artery', 'popliteal-artery', 'anterior-tibial-artery', 'posterior-tibial-artery']},
          {'name': 'Veins', 'parts': ['iliac-veins', 'femoral-vein', 'great-saphenous-vein']}, {'name': 'Lymph nodes', 'parts': list(L)},
          {'name': 'Bones', 'parts': ['hip-bone', 'femur', 'patella', 'tibia', 'fibula'] + TARSALS + ['metatarsals', 'toe-phalanges', 'sesamoids']},
          {'name': 'Joints and ligaments', 'parts': list(J)}, {'name': 'Bursae', 'parts': list(BU)}]
    return parts, G, byreg, tend

PARTS, GROUPS, BYREG, TEND = build()
ALLM = [m[0] for m in MUSCLES]
SUPER = [m[0] for m in MUSCLES if m[4] == 's']
SUPER_T = ['t-' + m for m in SUPER if m in TENDONS] + ['calcaneal-tendon']
SOFT = ALLM + TEND
NERVES = ['femoral-nerve', 'saphenous-nerve', 'sciatic-nerve', 'tibial-nerve', 'common-fibular-nerve']
ARTS = ['common-iliac-artery', 'external-iliac-artery', 'femoral-artery', 'popliteal-artery', 'anterior-tibial-artery', 'posterior-tibial-artery']
VEINS = ['iliac-veins', 'femoral-vein', 'great-saphenous-vein']
NODES = ['superficial-inguinal-nodes', 'deep-inguinal-nodes', 'external-iliac-nodes', 'popliteal-nodes', 'leg-nodes']
NV = NERVES + ARTS + VEINS + NODES
BONES = ['hip-bone', 'femur', 'patella', 'tibia', 'fibula'] + TARSALS + ['metatarsals', 'toe-phalanges', 'sesamoids']
KNEE = ['knee-capsule', 'medial-meniscus', 'lateral-meniscus', 'meniscal-ligaments', 'acl', 'pcl', 'mcl', 'lcl', 'patellar-ligament', 'posterior-knee-ligaments', 'infrapatellar-fat-pad']
JOINTS = list(PARTS[k] and k for k in ['acetabular-labrum', 'transverse-acetabular-ligament', 'obturator-membrane', 'pelvic-ligaments'] + KNEE + ['tibiofibular-joints', 'deltoid-ligament', 'talocalcaneal-ligament', 'long-plantar-ligament', 'tmt-ligaments', 'toe-joints'])
FASCIA = ['inguinal-ligament', 'iliotibial-tract', 'interosseous-membrane-leg']
BURSAE = ['prepatellar-bursae', 'infrapatellar-bursae', 'suprapatellar-bursa', 'anserine-bursa', 'semimembranosus-bursa', 'gastrocnemius-bursae', 'biceps-femoris-bursae', 'trochanteric-bursae', 'gluteal-bursae', 'iliopectineal-bursa', 'calcaneal-bursae', 'malleolar-bursae']
THIGH_UP = BYREG['gluteal'] + BYREG['hip'] + ['t-' + m for m in BYREG['gluteal'] + BYREG['hip'] if m in TENDONS] + ['hip-bone']
ABOVE_KNEE = THIGH_UP + BYREG['anterior-thigh'] + BYREG['medial-thigh'] + BYREG['posterior-thigh'] + ['t-' + m for m in BYREG['anterior-thigh'] + BYREG['medial-thigh'] + BYREG['posterior-thigh'] if m in TENDONS] + ['femur', 'iliotibial-tract']
NV_PELVIS = ['common-iliac-artery', 'external-iliac-artery', 'iliac-veins', 'external-iliac-nodes']
NV_ABOVE_KNEE = NV_PELVIS + ['femoral-nerve', 'femoral-artery', 'femoral-vein', 'sciatic-nerve', 'superficial-inguinal-nodes', 'deep-inguinal-nodes']
FRONT = [0, 0.05, 1]; BACK = [0, 0.1, -1]; MED = [1, 0.05, 0.15]; LAT = [-1, 0.05, 0.15]; UP = [0, 1, 0]

LOWER_LIMB = {
 'name': 'Lower limb', 'short': 'Lower limb', 'icon': '🦵', 'model': 'organs/lower-limb.glb?v=1',
 'tagline': 'Buttock to toes in layers: skin, muscles, nerves, vessels, hip, knee and ankle joints, bones',
 'frame': ['hip-bone', 'femur', 'tibia', 'fibula', 'metatarsals', 'calcaneus'],
 'hidden': ['skin'],
 'zoom': 0.66,   # organ zoom multiplies the camera distance (below 1 = closer)
 'planes': [
  # perpendicular to each bone's long axis (principal axis of the app's femur and tibia), at mid-thigh and mid-leg
  {'id': 'thigh', 'name': 'Across the thigh', 'type': 'axis', 'normal': [0.0385, -0.9977, -0.0551], 'through': [-0.1026, 0.6945, -0.0066], 'toward': [0.0385, -0.9977, -0.0551], 'up': [0, 0, 1]},
  {'id': 'leg', 'name': 'Across the leg', 'type': 'axis', 'normal': [-0.0287, -0.999, -0.0332], 'through': [-0.1124, 0.3206, -0.0208], 'toward': [-0.0287, -0.999, -0.0332], 'up': [0, 0, 1]},
  {'id': 'knee', 'name': 'Sagittal through the knee', 'type': 'axis', 'normal': [-1, 0, 0], 'through': 'knee-capsule', 'toward': [-1, 0, 0], 'up': [0, 1, 0]},
  {'id': 'hip', 'name': 'Coronal through the hip', 'type': 'axis', 'normal': [0, 0, 1], 'through': 'acetabular-labrum', 'toward': [0, 0, 1], 'up': [0, 1, 0]},
 ],
 'steps': [
  {'name': 'Surface of the lower limb', 'text': 'The right lower limb from the front with the skin intact. The great saphenous vein climbs the medial side to the groin, where the superficial inguinal nodes lie below the inguinal ligament.', 'cut': False, 'show': ['skin'], 'hide': SOFT + BONES + JOINTS + BURSAE + FASCIA + NERVES + ARTS + ['iliac-veins', 'femoral-vein'] + NODES[1:], 'view': {'dir': FRONT, 'up': UP}},
  {'name': 'Superficial muscles from the front', 'text': 'Skin removed. The quadriceps (rectus femoris and the vasti) fills the front of the thigh, crossed by sartorius; the adductors and gracilis lie medially; tensor fasciae latae and the iliotibial tract laterally. In the leg, tibialis anterior and the long extensors lie in front of the interosseous membrane, the fibulars laterally.', 'cut': False, 'hide': NV + JOINTS + BURSAE, 'view': {'dir': FRONT, 'up': UP}},
  {'name': 'Superficial muscles from behind', 'text': 'Gluteus maximus covers the buttock; the hamstrings (biceps femoris laterally, semitendinosus and semimembranosus medially) fill the back of the thigh and bound the popliteal fossa above, the two heads of gastrocnemius below; soleus and the calcaneal tendon form the calf.', 'cut': False, 'hide': NV + JOINTS + BURSAE, 'view': {'dir': BACK, 'up': UP}},
  {'name': 'Deep muscles of the hip and thigh', 'text': 'Gluteus maximus and the superficial thigh muscles removed: gluteus medius and minimus, piriformis and the short lateral rotators (gemelli, obturator internus, quadratus femoris) behind the hip; iliopsoas, vastus intermedius, adductor brevis and magnus, and semimembranosus.', 'cut': False, 'hide': SUPER + SUPER_T + NV + JOINTS + BURSAE, 'view': {'dir': [-0.6, 0.1, -1], 'up': UP}},
  {'name': 'Deep muscles of the leg and foot', 'text': 'The calf opened: tibialis posterior, flexor digitorum longus and flexor hallucis longus under soleus, with popliteus behind the knee. In the sole, the deeper layers: quadratus plantae, lumbricals, flexor hallucis brevis, adductor hallucis and the interossei.', 'cut': False, 'hide': SUPER + SUPER_T + NV + JOINTS + BURSAE + THIGH_UP, 'focus': ['tibia', 'fibula', 'calcaneus', 'tibialis-posterior'], 'view': {'dir': [0.3, 0.1, -1], 'up': UP}},
  {'name': 'Nerves and vessels of the whole limb', 'text': 'Muscles see-through. External iliac → femoral artery under the inguinal ligament → popliteal artery behind the knee → anterior and posterior tibial arteries. The femoral nerve enters the front of the thigh; the sciatic nerve runs down the back and divides into the tibial and common fibular nerves. The great saphenous vein runs superficially on the medial side.', 'cut': False, 'ghost': SOFT, 'hide': JOINTS + BURSAE, 'view': {'dir': [0.5, 0.05, 1], 'up': UP}},
  {'name': 'Femoral triangle', 'text': 'Below the inguinal ligament, bounded by sartorius and adductor longus: from lateral to medial the femoral nerve, artery and vein (NAV), then the femoral canal with the deep inguinal nodes. The great saphenous vein joins the femoral vein here.', 'cut': False, 'ghost': ['sartorius', 'adductor-longus', 'pectineus', 'iliacus', 'psoas-major', 'rectus-femoris', 'tensor-fasciae-latae', 'vastus-medialis', 't-sartorius', 't-psoas-major', 't-adductor-longus'], 'hide': JOINTS + BURSAE, 'focus': ['femoral-artery', 'femoral-vein', 'inguinal-ligament', 'superficial-inguinal-nodes', 'deep-inguinal-nodes'], 'zoom': 1.3, 'view': {'dir': [0.3, -0.1, 1], 'up': UP}},
  {'name': 'Gluteal region and sciatic nerve', 'text': 'Gluteus maximus see-through: the sciatic nerve leaves the greater sciatic foramen below piriformis and runs over the short lateral rotators, midway between the greater trochanter and the ischial tuberosity, into the back of the thigh.', 'cut': False, 'ghost': ['gluteus-maximus', 't-gluteus-maximus', 'gluteus-medius', 't-gluteus-medius', 'biceps-femoris', 'semitendinosus', 't-biceps-femoris', 't-semitendinosus'], 'hide': JOINTS + BURSAE + NV_PELVIS + ['femoral-nerve', 'femoral-artery', 'femoral-vein', 'great-saphenous-vein', 'superficial-inguinal-nodes', 'deep-inguinal-nodes'], 'focus': ['sciatic-nerve', 'piriformis', 'gluteus-maximus'], 'view': {'dir': [-0.3, 0.1, -1], 'up': UP}},
  {'name': 'Popliteal fossa', 'text': 'Behind the knee, from superficial to deep: the tibial and common fibular nerves, the popliteal vein, then the popliteal artery on the joint capsule, with the popliteal nodes in the fat. Biceps femoris bounds it laterally, semimembranosus and semitendinosus medially, and the gastrocnemius heads below.', 'cut': False, 'ghost': ['biceps-femoris', 'semitendinosus', 'semimembranosus', 'gastrocnemius', 'plantaris', 't-biceps-femoris', 't-semitendinosus', 't-semimembranosus', 't-plantaris'], 'hide': JOINTS + BURSAE + THIGH_UP + NV_PELVIS, 'focus': ['popliteal-artery', 'popliteal-nodes', 'tibial-nerve', 'common-fibular-nerve'], 'zoom': 1.3, 'view': {'dir': BACK, 'up': UP}},
  {'name': 'Thigh in cross-section', 'text': 'Across the middle of the thigh: the femur in the centre; the front compartment (quadriceps, sartorius; femoral nerve branches), the medial compartment (adductors, gracilis; obturator nerve) and the back compartment (hamstrings; sciatic nerve). The femoral vessels lie in the adductor canal under sartorius.', 'cut': True, 'plane': 0, 'hide': ['skin'] + JOINTS + BURSAE + THIGH_UP + NV_PELVIS, 'focus': ['femur', 'vastus-lateralis', 'adductor-magnus', 'rectus-femoris'], 'zoom': 1.5},
  {'name': 'Leg in cross-section', 'text': 'Across the middle of the leg: tibia and fibula joined by the interosseous membrane; the anterior compartment (tibialis anterior, long extensors; anterior tibial vessels and deep fibular nerve), lateral compartment (fibulars) and the superficial and deep posterior compartments (calf; posterior tibial vessels and tibial nerve). Swelling in a tight compartment causes compartment syndrome.', 'cut': True, 'plane': 1, 'hide': ['skin'] + JOINTS + BURSAE + ABOVE_KNEE + NV_ABOVE_KNEE, 'focus': ['tibia', 'fibula', 'soleus', 'tibialis-anterior'], 'zoom': 1.5},
  {'name': 'Hip joint', 'text': 'Muscles removed: the femoral head sits deep in the acetabulum, deepened by the labrum and bridged below by the transverse acetabular ligament. The hip is a stable ball-and-socket joint, unlike the shoulder. (The hip capsule and its ligaments are not in the source model.)', 'cut': False, 'hide': SOFT + NV + FASCIA[1:] + BURSAE[:9] + BURSAE[10:], 'focus': ['acetabular-labrum', 'transverse-acetabular-ligament', 'obturator-membrane'], 'view': {'dir': [-0.4, 0, 1], 'up': UP}},
  {'name': 'Hip in coronal section', 'text': 'A coronal cut through the hip: the femoral head in the acetabulum, the labrum at the rim, the neck at about 125° to the shaft, and gluteus medius and minimus above the greater trochanter.', 'cut': True, 'plane': 3, 'hide': ['skin'] + NV + ['gluteus-maximus', 't-gluteus-maximus'], 'focus': ['acetabular-labrum', 'transverse-acetabular-ligament', 'obturator-membrane'], 'zoom': 0.75},
  {'name': 'Knee joint from the front', 'text': 'The knee with the capsule removed: the patella in the quadriceps tendon and patellar ligament, the medial and lateral menisci on the tibial plateau, the anterior and posterior cruciate ligaments in the notch, and the medial and lateral collateral ligaments at the sides.', 'cut': False, 'hide': SOFT + NV + BURSAE + ['knee-capsule', 'infrapatellar-fat-pad', 'iliotibial-tract'], 'ghost': ['patella'], 'focus': KNEE[1:9], 'zoom': 1.2, 'view': {'dir': [-0.15, 0.25, 1], 'up': UP}},
  {'name': 'Knee joint from behind', 'text': 'From behind: the posterior cruciate ligament crossing the anterior, the menisci, the lateral collateral ligament to the fibular head, the posterior capsular ligaments and the bursae of gastrocnemius and semimembranosus.', 'cut': False, 'hide': SOFT + NV + ['infrapatellar-fat-pad', 'iliotibial-tract'] + BURSAE[:4] + BURSAE[6:], 'ghost': ['knee-capsule'], 'focus': KNEE[1:9], 'zoom': 1.2, 'view': {'dir': [0.15, 0.25, -1], 'up': UP}},
  {'name': 'Knee in sagittal section', 'text': 'A sagittal cut through the knee: the patella and patellar ligament in front with the infrapatellar fat pad, the suprapatellar bursa above, the femoral condyle on the tibial plateau with a meniscus between, and the cruciate ligaments in the notch.', 'cut': True, 'plane': 2, 'hide': ['skin'] + THIGH_UP + NV_PELVIS, 'focus': ['knee-capsule', 'patella', 'suprapatellar-bursa'], 'zoom': 1.2},
  {'name': 'Ankle and foot', 'text': 'Bones and ligaments of the ankle and foot: the talus in the mortise of the tibia and fibula, the deltoid ligament medially, the tibiofibular ligaments, the calcaneus and the other tarsals, the long plantar ligament under the lateral arch, and the joints of the toes.', 'cut': False, 'hide': SOFT + NV + BURSAE + KNEE + ['interosseous-membrane-leg'], 'focus': ['talus', 'calcaneus', 'metatarsals', 'deltoid-ligament'], 'view': {'dir': [0.7, 0.3, 0.7], 'up': UP}},
  {'name': 'Bones of the lower limb', 'text': 'The skeleton of the limb: hip bone, femur, patella, tibia and fibula, 7 tarsals, 5 metatarsals and 14 phalanges, with the sesamoids of the great toe.', 'cut': False, 'hide': SOFT + NV + BURSAE + JOINTS + FASCIA, 'view': {'dir': FRONT, 'up': UP}},
 ],
 'groups': GROUPS,
 'parts': PARTS,
 'supply': {
  'arterial': 'Common iliac → external iliac → femoral artery (under the inguinal ligament; profunda femoris to the thigh) → popliteal artery (through the adductor hiatus) → anterior tibial (to dorsalis pedis) and posterior tibial (fibular branch; medial and lateral plantar arteries and the plantar arch). The buttock is supplied by the superior and inferior gluteal arteries from the internal iliac, and the medial thigh partly by the obturator artery.',
  'pathway': ['Common iliac artery', 'External iliac artery', 'Femoral artery', 'Popliteal artery', 'Anterior + posterior tibial arteries', 'Dorsalis pedis + plantar arch'],
  'venous': 'Deep veins accompany the arteries (popliteal → femoral → external iliac); superficial great saphenous vein (medial, to the femoral vein in the groin) and small saphenous vein (behind the lateral malleolus, to the popliteal vein). One-way valves and the calf muscle pump return blood upward; perforating veins link the two systems.',
  'nerve': 'Lumbar plexus: femoral nerve (front of thigh; saphenous to the medial leg) and obturator nerve (adductors). Sacral plexus: superior and inferior gluteal nerves (buttock) and the sciatic nerve (hamstrings), which divides into the tibial nerve (calf, sole) and common fibular nerve (front and lateral leg, dorsum of foot).',
  'lymph': 'Superficial lymphatics follow the great saphenous vein to the superficial inguinal nodes, and the small saphenous vein to the popliteal nodes; deep lymphatics follow the arteries to the popliteal and deep inguinal nodes, then to the external iliac nodes.',
  'notInModel': 'Not drawn: the hip joint capsule and its ligaments, plantar interossei, the obturator, gluteal, superficial and deep fibular and plantar nerves, the profunda femoris, gluteal, fibular and plantar arteries, the small saphenous and popliteal veins, the fascia lata (other than the iliotibial tract) and the retinacula of the ankle. They are described in the text.',
 },
 'about': 'The right lower limb assembled from the models in the 3D Anatomy body: BodyParts3D bones, muscles, tendons and knee ligaments; Z-Anatomy femur, joint capsules, menisci, ligaments, bursae, nerves and lymph nodes; limb and iliac vessels as fitted in the app; MakeHuman skin.',
 'credit': 'Hip bone, patella, tibia, fibula, foot bones, muscles, tendons, cruciate, collateral and patellar ligaments, iliotibial tract, inguinal ligament and interosseous membrane: BodyParts3D, © The Database Center for Life Science (CC BY-SA 2.1 JP). Femur, joint capsules, menisci, other ligaments, bursae, nerves, lymph nodes and limb vessels: Z-Anatomy (CC BY-SA 4.0), as fitted in the app; iliac vessels from the app body. Skin: MakeHuman (CC0).',
}

# A plane picked from its button frames and clears the view like the step that uses it.
for _st in LOWER_LIMB['steps']:
    if _st.get('cut') and _st.get('focus'):
        _pl = LOWER_LIMB['planes'][_st.get('plane', 0)]
        _pl.setdefault('focus', _st['focus']); _pl.setdefault('hide', [h for h in _st.get('hide', []) if h != 'skin'])
        if _st.get('zoom'): _pl.setdefault('zoom', _st['zoom'])


def spec_lower_limb():
    """Build rules for organs.spec.json (written by make_spec_regions.py)."""
    M = '@repo/models/'
    parts = [{'id': 'skin', 'match': '^ll_skin_R$', 'file': 'data/lower_limb.json', 'color': '#e2b79c', 'cap': False}]
    for (pid, name, mesh, reg, *_r) in MUSCLES:
        parts.append({'id': pid, 'match': f'^m_{mesh}_R$', 'color': REGION_COLOR[reg], 'cap': True, 'rough': 0.75})
    parts.append({'id': 'calcaneal-tendon', 'match': '^m_calcaneal-tendon_R$', 'color': '#eee3cb', 'cap': True, 'rough': 0.6})
    for t in TENDONS:
        parts.append({'id': 't-' + t, 'match': f'^t_{t}_R$', 'color': '#eee3cb', 'cap': True, 'rough': 0.6})
    bone = '#ece2cc'
    parts.append({'id': 'femur', 'match': '^za_femur_2__', 'color': bone, 'cap': True})
    for b in ('hip-bone', 'patella', 'tibia', 'fibula'):
        parts.append({'id': b, 'match': f'^b_{b}_R$', 'color': bone, 'cap': True})
    for t in TARSALS:
        parts.append({'id': t, 'match': f'^b_foot-bones_R__{t}$', 'color': '#e6dcc4', 'cap': True})
    parts.append({'id': 'metatarsals', 'match': '^b_foot-bones_R__metatarsal-', 'color': bone, 'cap': True})
    parts.append({'id': 'toe-phalanges', 'match': '^b_foot-bones_R__.*phalanx', 'color': '#e9dfc8', 'cap': True})
    parts.append({'id': 'sesamoids', 'match': '^b_foot-bones_R__.*sesamoid', 'color': '#e9dfc8', 'cap': True})
    lig = '#cfd6cf'
    J = {'acetabular-labrum': 'acetabular_labrum', 'transverse-acetabular-ligament': 'transverse_acetabular_ligament', 'obturator-membrane': 'obturator_membrane',
         'pelvic-ligaments': '(anterior_sacro_iliac|posterior_sacro_iliac|sacrotuberous)_ligament', 'knee-capsule': 'knee_joint_capsule', 'medial-meniscus': 'medial_meniscus',
         'lateral-meniscus': 'lateral_meniscus', 'meniscal-ligaments': '(transverse_ligament_of_knee|meniscotibial_ligaments)', 'posterior-knee-ligaments': '(arcuate_popliteal|oblique_popliteal|popliteofibular)_ligament',
         'infrapatellar-fat-pad': 'infrapatellar_fat_pad', 'tibiofibular-joints': '(anterior_tibiofibular_ligament|posterior_tibiofibular_ligament|superior_tibiofibular_joint_capsule)',
         'deltoid-ligament': 'tibionavicular_ligament', 'talocalcaneal-ligament': 'talocalcaneal_interosseous_ligament', 'tmt-ligaments': '(dorsal|plantar)_tarsometatarsal_ligaments',
         'toe-joints': '(metatarsophalangeal_joint_capsules|collateral_metatarsophalangeal_ligaments|plantar_metatarsophalangeal_ligaments|proximal_interphalangeal_joint_capsules_foot|distal_interphalangeal_joint_capsules_foot|great_toe_interphalangeal_joint_capsule|collateral_interphalangeal_ligaments_foot|plantar_interphalangeal_ligaments)'}
    for k, rx in J.items():
        r = {'id': k, 'match': f'^zj_({rx})_r_1$', 'color': '#e8d38a' if k == 'infrapatellar-fat-pad' else ('#d9d3b8' if 'meniscus' in k else lig), 'cap': True, 'rough': 0.7}
        if k == 'knee-capsule': r['opacity'] = 0.7
        parts.append(r)
    parts.append({'id': 'mcl', 'match': '^f_medial-collateral-ligament_R$|^zj_deep_medial_collateral_ligament_r_1$', 'color': lig, 'cap': True})
    for k, nm in (('acl', 'anterior-cruciate-ligament'), ('pcl', 'posterior-cruciate-ligament'), ('lcl', 'lateral-collateral-ligament'), ('patellar-ligament', 'patellar-ligament'),
                  ('long-plantar-ligament', 'long-plantar-ligament'), ('inguinal-ligament', 'inguinal-ligament'), ('iliotibial-tract', 'iliotibial-tract')):
        parts.append({'id': k, 'match': f'^f_{nm}_R$', 'color': lig, 'cap': True})
    parts.append({'id': 'interosseous-membrane-leg', 'match': '^f_interosseous-membrane-leg_R$', 'color': lig, 'cap': False})
    BU = {'prepatellar-bursae': '(subcutaneous|subfascial|subtendinous)_prepatellar_bursa', 'infrapatellar-bursae': '(subcutaneous_infrapatellar|deep_infrapatellar|subcutaneous)_bursa(_of_tibial_tuberosity)?',
          'suprapatellar-bursa': 'suprapatellar_bursa', 'anserine-bursa': 'anserine_bursa', 'semimembranosus-bursa': 'semimembranosus_bursa',
          'gastrocnemius-bursae': '(lateral|medial)_subtendinous_bursa_of_gastrocnemius', 'biceps-femoris-bursae': '(inferior_subtendinous|superior)_bursa_of_biceps_femoris',
          'trochanteric-bursae': '(subcutaneous_trochanteric_bursa|trochanteric_bursa_of_gluteus_(maximus|medius|minimus))', 'gluteal-bursae': '(intermuscular_gluteal_bursae|sciatic_bursa_of_(gluteus_maximus|obturator_internus))',
          'iliopectineal-bursa': 'iliopectineal_bursa', 'calcaneal-bursae': '(subcutaneous|subtendinous)_calcaneal_bursa', 'malleolar-bursae': 'subcutaneous_bursa_of_(lateral|medial)_malleolus'}
    for k, rx in BU.items():
        parts.append({'id': k, 'match': f'^zj_{rx}_r_1$', 'color': '#9cc3e4', 'opacity': 0.8, 'cap': True})
    nerve = '#f1c94a'
    for k, nm in (('femoral-nerve', 'femoral'), ('sciatic-nerve', 'sciatic'), ('tibial-nerve', 'tibial'), ('common-fibular-nerve', 'common_fibular')):
        parts.append({'id': k, 'match': f'^zn_{nm}_r$', 'color': nerve, 'rough': 0.5})
    parts.append({'id': 'saphenous-nerve', 'match': '^saphenous_nerve_R$', 'color': nerve, 'rough': 0.5})
    art, vein = '#d43a40', '#3f63c8'
    for k, nm in (('common-iliac-artery', 'common_iliac_R'), ('external-iliac-artery', 'external_iliac_artery_R'), ('femoral-artery', 'femoral_artery_R'), ('popliteal-artery', 'popliteal_artery_R'),
                  ('anterior-tibial-artery', 'anterior_tibial_artery_R'), ('posterior-tibial-artery', 'posterior_tibial_artery_R')):
        parts.append({'id': k, 'match': f'^{nm}$', 'color': art, 'rough': 0.45})
    for k, nm in (('iliac-veins', 'iliac_veins_R'), ('femoral-vein', 'femoral_vein_R'), ('great-saphenous-vein', 'great_saphenous_vein_R')):
        parts.append({'id': k, 'match': f'^{nm}$', 'color': vein, 'rough': 0.45})
    node = '#8fbf6a'
    for k, rx in (('superficial-inguinal-nodes', '(superolateral|superomedial|inferior)_superficial_inguinal_nodes'), ('deep-inguinal-nodes', '((proximal|intermediate)_deep_inguinal_node|(medial|intermediate|lateral)_lacunar_node)'),
                  ('external-iliac-nodes', '(medial|intermediate)_external_iliac_nodes'), ('popliteal-nodes', '(superficial|deep)_popliteal_nodes'), ('leg-nodes', '(anterior_tibial|posterior_tibial|fibular)_node')):
        parts.append({'id': k, 'match': f'^zj_{rx}_r_1$', 'color': node, 'cap': True})
    sources = [
     {'json': 'data/lower_limb.json'},
     {'file': M + 'anatomyverse-limbs.glb', 'only': '_R$|_R__'},
     {'file': M + 'zanatomy-limbbones.glb', 'only': '^za_femur_2__'},
     {'file': M + 'zanatomy-joints-lower.glb', 'only': '_r_1$'},
     {'file': M + 'zanatomy-bursae.glb', 'only': '_r_1$'},
     {'file': M + 'zanatomy-nerves-r2.glb', 'only': '^zn_(femoral|sciatic|tibial|common_fibular)_r$'},
     {'file': M + 'anatomyverse-limbsupply-r2.glb', 'only': '^(femoral|popliteal|anterior_tibial|posterior_tibial)_artery_R$|^(femoral|great_saphenous)_vein_R$|^saphenous_nerve_R$'},
     {'file': M + 'anatomyverse-organs.glb', 'only': '^(common_iliac_R|external_iliac_artery_R|iliac_veins_R)$'},
     {'file': M + 'zanatomy-lymph-lower.glb', 'only': '_r_1$'},
    ]
    return {'sources': sources, 'simplify': {'ratio': 0.7, 'error': 0.0008}, 'parts': parts}
