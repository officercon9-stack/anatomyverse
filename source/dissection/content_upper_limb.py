# Dissection content: right upper limb, a regional dissection from skin to bone.
# Written from standard anatomy texts (origin, insertion, action, nerve and artery as usually taught); pending expert review.
# MUSCLES drives both the content and the build rules (spec_upper_limb), so a muscle is listed once.
from content_kidney_heart import P

# id, display name, mesh (BodyParts3D name in anatomyverse-limbs.glb), region, layer (s = superficial, d = deep),
# origin, insertion, action, nerve, artery
MUSCLES = [
 ('trapezius', 'Trapezius', 'trapezius', 'girdle', 's', 'External occipital protuberance, nuchal ligament and spines of C7–T12', 'Lateral third of the clavicle, acromion and spine of the scapula', 'Elevates, retracts and rotates the scapula upward (with serratus anterior) so the arm can rise above the head', 'Accessory nerve (XI); C3–C4 for sensation', 'Transverse cervical artery'),
 ('latissimus-dorsi', 'Latissimus dorsi', 'latissimus-dorsi', 'girdle', 's', 'Spines of T7–L5, thoracolumbar fascia, iliac crest and lower 3–4 ribs', 'Floor of the intertubercular sulcus of the humerus', 'Extends, adducts and medially rotates the arm (climbing, swimming)', 'Thoracodorsal nerve (C6–C8)', 'Thoracodorsal artery'),
 ('pectoralis-major', 'Pectoralis major', 'pectoralis-major', 'girdle', 's', 'Medial half of the clavicle, sternum, costal cartilages 1–6 and external oblique aponeurosis', 'Lateral lip of the intertubercular sulcus', 'Adducts and medially rotates the arm; the clavicular head flexes it', 'Lateral and medial pectoral nerves (C5–T1)', 'Pectoral branches of the thoracoacromial artery'),
 ('serratus-anterior', 'Serratus anterior', 'serratus-anterior', 'girdle', 's', 'Outer surfaces of ribs 1–8', 'Costal surface of the medial border of the scapula', 'Protracts the scapula and rotates it upward; holds it against the chest wall (paralysis gives a winged scapula)', 'Long thoracic nerve (C5–C7)', 'Lateral thoracic and thoracodorsal arteries'),
 ('pectoralis-minor', 'Pectoralis minor', 'pectoralis-minor', 'girdle', 'd', 'Ribs 3–5 near their cartilages', 'Coracoid process', 'Depresses and protracts the scapula; a landmark dividing the axillary artery into three parts', 'Medial pectoral nerve (C8–T1)', 'Thoracoacromial artery'),
 ('subclavius', 'Subclavius', 'subclavius', 'girdle', 'd', 'Junction of the 1st rib and its cartilage', 'Groove on the underside of the clavicle', 'Anchors and depresses the clavicle', 'Nerve to subclavius (C5–C6)', 'Clavicular branch of the thoracoacromial artery'),
 ('rhomboid-major', 'Rhomboid major', 'rhomboid-major', 'girdle', 'd', 'Spines of T2–T5', 'Medial border of the scapula below the spine', 'Retracts the scapula and rotates the glenoid downward', 'Dorsal scapular nerve (C5)', 'Dorsal scapular artery'),
 ('rhomboid-minor', 'Rhomboid minor', 'rhomboid-minor', 'girdle', 'd', 'Nuchal ligament and spines of C7–T1', 'Medial border of the scapula at the root of the spine', 'Retracts the scapula', 'Dorsal scapular nerve (C5)', 'Dorsal scapular artery'),
 ('levator-scapulae', 'Levator scapulae', 'levator-scapulae', 'girdle', 'd', 'Transverse processes of C1–C4', 'Superior angle of the scapula', 'Elevates the scapula and tilts the glenoid downward', 'Dorsal scapular nerve (C5) and C3–C4', 'Dorsal scapular artery'),
 ('deltoid', 'Deltoid', 'deltoid', 'shoulder', 's', 'Lateral third of the clavicle, acromion and spine of the scapula', 'Deltoid tuberosity of the humerus', 'Abducts the arm from about 15° to 90°; front fibres flex, back fibres extend', 'Axillary nerve (C5–C6)', 'Posterior circumflex humeral artery and deltoid branch of the thoracoacromial artery'),
 ('supraspinatus', 'Supraspinatus', 'supraspinatus', 'shoulder', 'd', 'Supraspinous fossa of the scapula', 'Superior facet of the greater tubercle', 'Starts abduction (first 15°); rotator cuff muscle holding the humeral head in the glenoid; its tendon passes under the acromion', 'Suprascapular nerve (C5–C6)', 'Suprascapular artery'),
 ('infraspinatus', 'Infraspinatus', 'infraspinatus', 'shoulder', 'd', 'Infraspinous fossa of the scapula', 'Middle facet of the greater tubercle', 'Laterally rotates the arm; rotator cuff', 'Suprascapular nerve (C5–C6)', 'Suprascapular and circumflex scapular arteries'),
 ('teres-minor', 'Teres minor', 'teres-minor', 'shoulder', 'd', 'Upper lateral border of the scapula', 'Inferior facet of the greater tubercle', 'Laterally rotates the arm; rotator cuff', 'Axillary nerve (C5–C6)', 'Circumflex scapular artery'),
 ('subscapularis', 'Subscapularis', 'subscapularis', 'shoulder', 'd', 'Subscapular fossa', 'Lesser tubercle of the humerus', 'Medially rotates the arm; rotator cuff', 'Upper and lower subscapular nerves (C5–C6)', 'Subscapular artery'),
 ('teres-major', 'Teres major', 'teres-major', 'shoulder', 'd', 'Inferior angle of the scapula', 'Medial lip of the intertubercular sulcus', 'Adducts and medially rotates the arm', 'Lower subscapular nerve (C5–C6)', 'Circumflex scapular and thoracodorsal arteries'),
 ('biceps-brachii', 'Biceps brachii', 'biceps-brachii', 'arm', 's', 'Long head: supraglenoid tubercle (tendon runs inside the shoulder joint); short head: tip of the coracoid process', 'Radial tuberosity and, through the bicipital aponeurosis, the forearm fascia', 'Strongest supinator; flexes the elbow and the shoulder', 'Musculocutaneous nerve (C5–C6)', 'Muscular branches of the brachial artery'),
 ('coracobrachialis', 'Coracobrachialis', 'coracobrachialis', 'arm', 'd', 'Tip of the coracoid process', 'Middle of the medial humerus', 'Flexes and adducts the arm; pierced by the musculocutaneous nerve', 'Musculocutaneous nerve (C5–C7)', 'Brachial artery'),
 ('brachialis', 'Brachialis', 'brachialis', 'arm', 'd', 'Lower half of the front of the humerus', 'Coronoid process and tuberosity of the ulna', 'Main flexor of the elbow in every forearm position', 'Musculocutaneous nerve (C5–C6), with a small radial nerve supply', 'Brachial artery and radial recurrent artery'),
 ('triceps-brachii', 'Triceps brachii', 'triceps-brachii', 'arm', 's', 'Long head: infraglenoid tubercle; lateral and medial heads: back of the humerus above and below the radial groove', 'Olecranon of the ulna', 'Extends the elbow; the long head also steadies the shoulder', 'Radial nerve (C6–C8)', 'Profunda brachii artery'),
 ('anconeus', 'Anconeus', 'anconeus', 'arm', 's', 'Back of the lateral epicondyle', 'Lateral olecranon and upper back of the ulna', 'Assists extension and steadies the elbow', 'Radial nerve (C7–C8)', 'Recurrent interosseous artery'),
 ('pronator-teres', 'Pronator teres', 'pronator-teres', 'flexor', 's', 'Medial epicondyle (common flexor origin) and coronoid process', 'Middle of the lateral radius', 'Pronates the forearm; the median nerve passes between its two heads', 'Median nerve (C6–C7)', 'Ulnar artery and anterior ulnar recurrent artery'),
 ('flexor-carpi-radialis', 'Flexor carpi radialis', 'flexor-carpi-radialis', 'flexor', 's', 'Medial epicondyle', 'Base of the 2nd metacarpal', 'Flexes and abducts the wrist; its tendon guides you to the radial pulse just lateral to it', 'Median nerve (C6–C7)', 'Radial artery'),
 ('palmaris-longus', 'Palmaris longus', 'palmaris-longus', 'flexor', 's', 'Medial epicondyle', 'Flexor retinaculum and palmar aponeurosis', 'Weak wrist flexor; absent in about 15% of people and used as a tendon graft', 'Median nerve (C7–C8)', 'Ulnar artery'),
 ('flexor-carpi-ulnaris', 'Flexor carpi ulnaris', 'flexor-carpi-ulnaris', 'flexor', 's', 'Medial epicondyle, olecranon and back of the ulna', 'Pisiform, hook of the hamate and 5th metacarpal', 'Flexes and adducts the wrist; the ulnar nerve enters the forearm between its heads', 'Ulnar nerve (C7–T1)', 'Ulnar artery'),
 ('flexor-digitorum-superficialis', 'Flexor digitorum superficialis', 'flexor-digitorum-superficialis', 'flexor', 'd', 'Medial epicondyle, coronoid process and front of the radius', 'Sides of the middle phalanges of fingers 2–5 (each tendon splits round a profundus tendon)', 'Flexes the proximal interphalangeal joints, then the knuckles and the wrist', 'Median nerve (C7–T1)', 'Ulnar and radial arteries'),
 ('flexor-digitorum-profundus', 'Flexor digitorum profundus', 'flexor-digitorum-profundus', 'flexor', 'd', 'Front and medial side of the ulna and the interosseous membrane', 'Bases of the distal phalanges of fingers 2–5', 'Only muscle that flexes the distal interphalangeal joints', 'Medial half: ulnar nerve; lateral half: anterior interosseous nerve (median) (C8–T1)', 'Anterior interosseous and ulnar arteries'),
 ('flexor-pollicis-longus', 'Flexor pollicis longus', 'flexor-pollicis-longus', 'flexor', 'd', 'Front of the radius and the interosseous membrane', 'Base of the distal phalanx of the thumb', 'Flexes the thumb, especially its tip', 'Anterior interosseous nerve (median) (C8–T1)', 'Anterior interosseous artery'),
 ('pronator-quadratus', 'Pronator quadratus', 'pronator-quadratus', 'flexor', 'd', 'Lower quarter of the front of the ulna', 'Lower quarter of the front of the radius', 'Main pronator; binds the lower radius and ulna together', 'Anterior interosseous nerve (median) (C8–T1)', 'Anterior interosseous artery'),
 ('brachioradialis', 'Brachioradialis', 'brachioradialis', 'extensor', 's', 'Upper lateral supracondylar ridge of the humerus', 'Base of the radial styloid process', 'Flexes the elbow, strongest with the forearm half-pronated (thumb up)', 'Radial nerve (C5–C6)', 'Radial recurrent artery'),
 ('extensor-carpi-radialis-longus', 'Extensor carpi radialis longus', 'extensor-carpi-radialis-longus', 'extensor', 's', 'Lower lateral supracondylar ridge', 'Back of the base of the 2nd metacarpal', 'Extends and abducts the wrist (needed for a firm grip)', 'Radial nerve (C6–C7)', 'Radial artery'),
 ('extensor-carpi-radialis-brevis', 'Extensor carpi radialis brevis', 'extensor-carpi-radialis-brevis', 'extensor', 's', 'Lateral epicondyle (common extensor origin)', 'Back of the base of the 3rd metacarpal', 'Extends and abducts the wrist; its origin is the usual site of tennis elbow', 'Deep branch of the radial nerve (C7–C8)', 'Radial artery'),
 ('extensor-digitorum', 'Extensor digitorum', 'extensor-digitorum', 'extensor', 's', 'Lateral epicondyle', 'Extensor expansions of fingers 2–5', 'Extends the fingers and the wrist', 'Posterior interosseous nerve (C7–C8)', 'Posterior interosseous artery'),
 ('extensor-digiti-minimi', 'Extensor digiti minimi', 'extensor-digiti-minimi', 'extensor', 's', 'Lateral epicondyle', 'Extensor expansion of the little finger', 'Extends the little finger', 'Posterior interosseous nerve (C7–C8)', 'Posterior interosseous artery'),
 ('supinator', 'Supinator', 'supinator', 'extensor', 'd', 'Lateral epicondyle, radial collateral and annular ligaments, supinator crest of the ulna', 'Lateral side of the upper third of the radius', 'Supinates the forearm; the deep branch of the radial nerve passes through it', 'Deep branch of the radial nerve (C5–C6)', 'Radial recurrent and posterior interosseous arteries'),
 ('abductor-pollicis-longus', 'Abductor pollicis longus', 'abductor-pollicis-longus', 'extensor', 'd', 'Back of the ulna, radius and interosseous membrane', 'Base of the 1st metacarpal', 'Abducts and extends the thumb at the carpometacarpal joint', 'Posterior interosseous nerve (C7–C8)', 'Posterior interosseous artery'),
 ('extensor-pollicis-brevis', 'Extensor pollicis brevis', 'extensor-pollicis-brevis', 'extensor', 'd', 'Back of the radius and interosseous membrane', 'Base of the proximal phalanx of the thumb', 'Extends the thumb at the knuckle; with abductor pollicis longus forms the front edge of the anatomical snuffbox', 'Posterior interosseous nerve (C7–C8)', 'Posterior interosseous artery'),
 ('extensor-pollicis-longus', 'Extensor pollicis longus', 'extensor-pollicis-longus', 'extensor', 'd', 'Back of the middle ulna and interosseous membrane', 'Base of the distal phalanx of the thumb', 'Extends the thumb; its tendon turns round the dorsal (Lister) tubercle and forms the back edge of the snuffbox', 'Posterior interosseous nerve (C7–C8)', 'Posterior interosseous artery'),
 ('extensor-indicis', 'Extensor indicis', 'extensor-indicis', 'extensor', 'd', 'Back of the lower ulna and interosseous membrane', 'Extensor expansion of the index finger', 'Extends the index finger independently (pointing)', 'Posterior interosseous nerve (C7–C8)', 'Posterior interosseous artery'),
 ('abductor-pollicis-brevis', 'Abductor pollicis brevis', 'abductor-pollicis-brevis', 'hand', 's', 'Flexor retinaculum, scaphoid and trapezium', 'Lateral base of the proximal phalanx of the thumb', 'Abducts the thumb (thenar muscle); weak in carpal tunnel syndrome', 'Recurrent branch of the median nerve (C8–T1)', 'Superficial palmar branch of the radial artery'),
 ('flexor-pollicis-brevis', 'Flexor pollicis brevis', 'flexor-pollicis-brevis', 'hand', 's', 'Flexor retinaculum and trapezium', 'Base of the proximal phalanx of the thumb', 'Flexes the thumb at the knuckle (thenar muscle)', 'Recurrent branch of the median nerve; deep head often ulnar', 'Superficial palmar branch of the radial artery'),
 ('opponens-pollicis', 'Opponens pollicis', 'opponens-pollicis', 'hand', 'd', 'Flexor retinaculum and trapezium', 'Lateral side of the 1st metacarpal', 'Opposes the thumb, turning its pad to face the fingers', 'Recurrent branch of the median nerve (C8–T1)', 'Superficial palmar branch of the radial artery'),
 ('adductor-pollicis', 'Adductor pollicis', 'adductor-pollicis', 'hand', 'd', 'Oblique head: capitate and bases of metacarpals 2–3; transverse head: shaft of the 3rd metacarpal', 'Medial base of the proximal phalanx of the thumb', 'Adducts the thumb (pinch, key grip)', 'Deep branch of the ulnar nerve (C8–T1)', 'Deep palmar arch'),
 ('abductor-digiti-minimi-hand', 'Abductor digiti minimi', 'abductor-digiti-minimi-hand', 'hand', 's', 'Pisiform', 'Medial base of the proximal phalanx of the little finger', 'Abducts the little finger (hypothenar muscle)', 'Deep branch of the ulnar nerve (C8–T1)', 'Ulnar artery'),
 ('flexor-digiti-minimi-brevis-hand', 'Flexor digiti minimi brevis', 'flexor-digiti-minimi-brevis-hand', 'hand', 's', 'Hook of the hamate and flexor retinaculum', 'Base of the proximal phalanx of the little finger', 'Flexes the little finger at the knuckle', 'Deep branch of the ulnar nerve (C8–T1)', 'Ulnar artery'),
 ('opponens-digiti-minimi-hand', 'Opponens digiti minimi', 'opponens-digiti-minimi-hand', 'hand', 'd', 'Hook of the hamate and flexor retinaculum', 'Medial side of the 5th metacarpal', 'Cups the palm by bringing the 5th metacarpal forward', 'Deep branch of the ulnar nerve (C8–T1)', 'Ulnar artery'),
 ('lumbricals-hand', 'Lumbricals', 'lumbricals-hand', 'hand', 'd', 'Tendons of flexor digitorum profundus in the palm', 'Lateral bands of the extensor expansions of fingers 2–5', 'Flex the knuckles while straightening the finger joints', 'Lateral two: median nerve; medial two: deep branch of the ulnar nerve', 'Superficial and deep palmar arches'),
 ('dorsal-interossei-hand', 'Dorsal interossei', 'dorsal-interossei-hand', 'hand', 'd', 'Adjacent sides of the metacarpals (two heads each)', 'Bases of the proximal phalanges and extensor expansions of fingers 2–4', 'Abduct the fingers from the middle finger (DAB)', 'Deep branch of the ulnar nerve (C8–T1)', 'Dorsal metacarpal arteries and deep palmar arch'),
 ('palmar-interossei-hand', 'Palmar interossei', 'palmar-interossei-hand', 'hand', 'd', 'Palmar sides of metacarpals 1, 2, 4 and 5', 'Extensor expansions of the same fingers', 'Adduct the fingers toward the middle finger (PAD)', 'Deep branch of the ulnar nerve (C8–T1)', 'Deep palmar arch'),
]
REGION_NAME = {'girdle': 'Muscles: shoulder girdle', 'shoulder': 'Muscles: shoulder', 'arm': 'Muscles: arm', 'flexor': 'Muscles: front of forearm', 'extensor': 'Muscles: back of forearm', 'hand': 'Muscles: hand'}
REGION_COLOR = {'girdle': '#b8574e', 'shoulder': '#c4655a', 'arm': '#c25b52', 'flexor': '#c9705f', 'extensor': '#b4544c', 'hand': '#cf7d6a'}
# Tendons present as separate meshes in the source model (others are part of their muscle mesh)
TENDONS = ['trapezius', 'latissimus-dorsi', 'pectoralis-major', 'pectoralis-minor', 'subclavius', 'rhomboid-major', 'deltoid', 'supraspinatus', 'teres-minor', 'subscapularis', 'biceps-brachii', 'coracobrachialis', 'brachialis', 'anconeus', 'pronator-teres', 'palmaris-longus', 'flexor-carpi-ulnaris', 'flexor-digitorum-superficialis', 'flexor-digitorum-profundus', 'pronator-quadratus', 'supinator', 'extensor-indicis', 'abductor-pollicis-brevis', 'flexor-pollicis-brevis', 'opponens-pollicis', 'adductor-pollicis', 'flexor-digiti-minimi-brevis-hand', 'opponens-digiti-minimi-hand', 'lumbricals-hand', 'dorsal-interossei-hand']

CARPALS = ['scaphoid', 'lunate', 'triquetrum', 'pisiform', 'trapezium', 'trapezoid', 'capitate', 'hamate']
CARPAL_TEXT = {
 'scaphoid': 'Largest bone of the proximal row, in the floor of the anatomical snuffbox; the commonest carpal fracture, and its blood enters from the far end, so the near pole can die after a fracture.',
 'lunate': 'Moon-shaped bone in the middle of the proximal row; the carpal bone most often dislocated, forward into the carpal tunnel.',
 'triquetrum': 'Pyramid-shaped bone of the proximal row, under the ulnar side of the wrist, carrying the pisiform.',
 'pisiform': 'Pea-shaped sesamoid bone in the tendon of flexor carpi ulnaris, felt at the base of the hypothenar eminence.',
 'trapezium': 'Saddle-shaped bone under the thumb; its joint with the 1st metacarpal lets the thumb oppose (and is a common site of arthritis).',
 'trapezoid': 'Small wedge-shaped bone of the distal row behind the index metacarpal.',
 'capitate': 'Largest carpal bone, at the centre of the wrist behind the 3rd metacarpal; the first to ossify.',
 'hamate': 'Wedge-shaped bone with a hook felt deep in the hypothenar eminence; the hook forms the medial wall of the carpal tunnel and of Guyon’s canal.',
}

ART = {'axilla': 'Axillary artery', 'arm': 'Brachial artery', 'forearm': 'Radial and ulnar arteries'}
BONE_A = 'Nutrient arteries from the neighbouring artery; periosteal branches from muscular arteries'

def build():
    parts = {}
    groups_m = {}
    for (pid, name, mesh, reg, layer, o, ins, act, nerve, art) in MUSCLES:
        desc = f'Origin: {o}. Insertion: {ins}. Action: {act}.'
        pri = 3 if layer == 's' else 2
        parts[pid] = P(name, desc, art, None, nerve, None, pri)
        groups_m.setdefault(reg, []).append(pid)
    tend = []
    names = {m[0]: (m[1], m[6]) for m in MUSCLES}
    for t in TENDONS:
        nm, ins = names[t]
        parts['t-' + t] = P(f'{nm} tendon', f'Tendon or aponeurosis of {nm}, attaching to: {ins[0].lower() + ins[1:]}.', None, None, None, None, 1, f'{nm} tendon')
        tend.append('t-' + t)
    B = {
     'clavicle': P('Clavicle', 'S-shaped strut holding the shoulder away from the trunk; the only bony link between the upper limb and the axial skeleton (at the sternoclavicular joint). The commonest bone broken in childhood, usually at the junction of its middle and outer thirds.', 'Suprascapular and thoracoacromial arteries', None, None, None, 3),
     'scapula': P('Scapula', 'Triangular shoulder blade over ribs 2–7, with the spine and acromion behind, the coracoid in front and the shallow glenoid cavity for the humerus. Moves on the chest wall as a gliding (scapulothoracic) joint.', 'Suprascapular, dorsal scapular and circumflex scapular arteries (the scapular anastomosis)', None, None, None, 3),
     'humerus': P('Humerus', 'Bone of the arm: head, anatomical and surgical necks, greater and lesser tubercles, shaft with the radial groove, and the trochlea and capitulum at the elbow. The axillary nerve lies at the surgical neck, the radial nerve in the radial groove and the ulnar nerve behind the medial epicondyle, so each is at risk with fractures there.', BONE_A, None, None, None, 3),
     'radius': P('Radius', 'Lateral forearm bone (thumb side). Its head turns in the annular ligament during pronation and supination; its wide lower end carries the wrist. The lower end is the site of the common Colles fracture.', BONE_A, None, None, None, 3),
     'ulna': P('Ulna', 'Medial forearm bone (little finger side), with the olecranon and coronoid process gripping the trochlea of the humerus at the elbow.', BONE_A, None, None, None, 3),
     'metacarpals': P('Metacarpals', 'Five bones of the palm, numbered from the thumb; the knuckles are their heads. A punch fracture is usually of the 5th metacarpal neck.', 'Palmar and dorsal metacarpal arteries', None, None, None, 2),
     'phalanges': P('Phalanges', 'Finger bones: three in each finger (proximal, middle, distal), two in the thumb.', 'Digital arteries', None, None, None, 2),
    }
    for c in CARPALS:
        B[c] = P(c.capitalize(), CARPAL_TEXT[c], 'Palmar and dorsal carpal arches', None, None, None, 2 if c in ('scaphoid', 'pisiform', 'hamate', 'trapezium') else 1)
    parts.update(B)
    J = {
     'sc-joint': P('Sternoclavicular joint', 'Saddle joint with an articular disc between the clavicle and the manubrium; the only joint attaching the limb to the trunk. Strong ligaments make dislocation rare.', 'Internal thoracic and suprascapular arteries', None, 'Medial supraclavicular nerve', None, 1, 'Sternoclavicular joint'),
     'ac-joint': P('Acromioclavicular joint', 'Plane joint between the acromion and the clavicle, steadied by the coracoclavicular ligament; separated in falls onto the shoulder.', 'Suprascapular and thoracoacromial arteries', None, 'Lateral pectoral and suprascapular nerves', None, 2, 'Acromioclavicular joint'),
     'shoulder-capsule': P('Shoulder joint capsule', 'Loose capsule of the glenohumeral joint, which trades stability for range; weakest below, so most dislocations go forward and down. The rotator cuff tendons blend with it.', 'Anterior and posterior circumflex humeral and suprascapular arteries', None, 'Axillary, suprascapular and lateral pectoral nerves', None, 3, 'Shoulder capsule'),
     'glenoid-labrum': P('Glenoid labrum', 'Fibrocartilage rim deepening the shallow glenoid cavity; the long head of biceps arises from its top. Tears (SLAP, Bankart) follow dislocation.', None, None, None, None, 2),
     'gh-ligaments': P('Glenohumeral ligaments', 'Thickenings of the front of the capsule (middle and inferior shown) that limit lateral rotation and abduction.', None, None, None, None, 1),
     'elbow-capsule': P('Elbow joint capsule', 'One capsule enclosing the hinge between humerus and ulna, the humeroradial joint and the proximal radio-ulnar joint.', 'Anastomosis round the elbow (collateral and recurrent arteries)', None, 'Musculocutaneous, radial, median and ulnar nerves', None, 2, 'Elbow capsule'),
     'ucl-elbow': P('Ulnar collateral ligament (elbow)', 'Triangular ligament from the medial epicondyle to the coronoid and olecranon; resists valgus stress (torn in throwing athletes).', None, None, None, None, 2, 'Ulnar collateral lig.'),
     'rcl-elbow': P('Radial collateral ligament (elbow)', 'Fan from the lateral epicondyle into the annular ligament.', None, None, None, None, 1, 'Radial collateral lig.'),
     'annular-ligament': P('Annular ligament of the radius', 'Ring round the radial head holding it against the ulna while it spins; in young children the head can slip out (pulled elbow).', None, None, None, None, 2, 'Annular ligament'),
     'interosseous-membrane': P('Interosseous membrane of the forearm', 'Sheet joining the radius and ulna; separates the front and back muscle compartments and passes force from the radius to the ulna.', 'Anterior and posterior interosseous arteries', None, None, None, 1, 'Interosseous membrane'),
     'wrist-capsule': P('Wrist joint capsule', 'Capsule of the radiocarpal joint between the radius (with its articular disc over the ulna) and the scaphoid, lunate and triquetrum.', 'Palmar and dorsal carpal arches', None, 'Anterior and posterior interosseous nerves', None, 2, 'Wrist capsule'),
     'palmar-wrist-ligaments': P('Palmar wrist ligaments', 'Radiocarpal (radioscaphocapitate), ulnocarpal (ulnolunate, ulnotriquetral), radiate carpal, pisotriquetral and palmar carpometacarpal ligaments: the strong front ligaments of the wrist.', None, None, None, None, 1, 'Palmar wrist ligaments'),
     'dorsal-wrist-ligaments': P('Dorsal wrist ligaments', 'Dorsal radiocarpal, intercarpal and carpometacarpal ligaments.', None, None, None, None, 1, 'Dorsal wrist ligaments'),
     'collateral-wrist-ligaments': P('Collateral wrist ligaments', 'Radial and ulnar collateral ligaments of the wrist and the scaphotrapeziotrapezoidal ligament.', None, None, None, None, 1, 'Collateral wrist ligaments'),
     'finger-joints': P('Finger joint capsules and ligaments', 'Capsules of the knuckle (metacarpophalangeal) and finger (interphalangeal) joints, their collateral ligaments, palmar plates and the deep transverse metacarpal ligaments that tie the metacarpal heads together.', 'Digital arteries', None, 'Digital nerves', None, 1, 'Finger joints'),
     'flexor-retinaculum': P('Flexor retinaculum', 'Band across the front of the carpus from the scaphoid and trapezium to the pisiform and hook of hamate, roofing the carpal tunnel (median nerve plus nine flexor tendons). It is cut to release carpal tunnel syndrome.', None, None, None, None, 2, 'Flexor retinaculum'),
    }
    parts.update(J)
    BU = {
     'subacromial-bursa': P('Subacromial bursa', 'Between the acromion and the supraspinatus tendon; inflamed in impingement (a painful arc from about 60° to 120° of abduction).', None, None, None, None, 2, 'Subacromial bursa'),
     'subdeltoid-bursa': P('Subdeltoid bursa', 'Under the deltoid over the greater tubercle; usually continuous with the subacromial bursa.', None, None, None, None, 1, 'Subdeltoid bursa'),
     'subcutaneous-acromial-bursa': P('Subcutaneous acromial bursa', 'Between the skin and the acromion.', None, None, None, None, 1, 'Subcut. acromial bursa'),
     'coracobrachial-bursa': P('Coracobrachial bursa', 'Between coracobrachialis and the shoulder capsule.', None, None, None, None, 1, 'Coracobrachial bursa'),
     'infraspinatus-bursa': P('Subtendinous bursa of infraspinatus', 'Between the infraspinatus tendon and the capsule.', None, None, None, None, 1, 'Infraspinatus bursa'),
     'teres-major-bursa': P('Subtendinous bursa of teres major', 'Between the teres major tendon and the humerus.', None, None, None, None, 1, 'Teres major bursa'),
     'triceps-bursa': P('Subtendinous bursa of triceps', 'Between the triceps tendon and the olecranon.', None, None, None, None, 1, 'Triceps bursa'),
     'bicipitoradial-bursa': P('Bicipitoradial bursa', 'Between the biceps tendon and the radial tuberosity, cushioning the tendon as the radius turns.', None, None, None, None, 1, 'Bicipitoradial bursa'),
    }
    parts.update(BU)
    N = {
     'brachial-plexus': P('Brachial plexus', 'Network formed by the ventral rami of C5–T1: roots → trunks (upper, middle, lower) in the neck → divisions behind the clavicle → cords (lateral, posterior, medial) round the axillary artery → terminal branches. The right side is shown.', 'Branches of the subclavian and axillary arteries', None, None, None, 3),
     'musculocutaneous-nerve': P('Musculocutaneous nerve', 'From the lateral cord (C5–C7); pierces coracobrachialis, supplies the front-of-arm muscles (coracobrachialis, biceps, brachialis), then becomes the lateral cutaneous nerve of the forearm.', None, None, None, None, 2, 'Musculocutaneous n.'),
     'axillary-nerve': P('Axillary nerve', 'From the posterior cord (C5–C6); winds round the surgical neck of the humerus with the posterior circumflex humeral artery to supply deltoid and teres minor and the skin over the lower deltoid ("regimental badge" area). Injured in shoulder dislocation and neck-of-humerus fracture.', None, None, None, None, 2, 'Axillary n.'),
     'radial-nerve': P('Radial nerve', 'Largest branch of the posterior cord (C5–T1); spirals in the radial groove behind the humerus (triceps), comes forward at the lateral elbow and divides into the superficial (skin) and deep (posterior interosseous) branches for all the back-of-forearm extensors. Damage in the groove causes wrist drop.', None, None, None, None, 3, 'Radial n.'),
     'median-nerve': P('Median nerve', 'From the lateral and medial cords (C6–T1); runs beside the brachial artery, through the cubital fossa and pronator teres, between the superficial and deep flexors, then through the carpal tunnel. Supplies most forearm flexors and the thenar muscles, and the skin of the lateral 3½ fingers.', None, None, None, None, 3, 'Median n.'),
     'ulnar-nerve': P('Ulnar nerve', 'From the medial cord (C8–T1); behind the medial epicondyle (the "funny bone"), into the forearm between the heads of flexor carpi ulnaris, then through Guyon’s canal to most of the small hand muscles and the skin of the medial 1½ fingers. Injury gives a claw hand.', None, None, None, None, 3, 'Ulnar n.'),
    }
    parts.update(N)
    V = {
     'subclavian-artery': P('Subclavian artery', 'Right one from the brachiocephalic trunk; arches over the 1st rib behind scalenus anterior and becomes the axillary artery at the outer border of the 1st rib.', None, None, None, None, 2, 'Subclavian a.'),
     'axillary-artery': P('Axillary artery', 'From the 1st rib to the lower border of teres major, in three parts round pectoralis minor; gives the superior thoracic, thoracoacromial, lateral thoracic, subscapular and two circumflex humeral arteries.', None, None, None, None, 3, 'Axillary a.'),
     'brachial-artery': P('Brachial artery', 'Continues the axillary artery down the medial arm beside the median nerve; gives the profunda brachii; felt medial to the biceps tendon in the cubital fossa (blood pressure cuff), where it divides into the radial and ulnar arteries.', None, None, None, None, 3, 'Brachial a.'),
     'radial-artery': P('Radial artery', 'Runs under brachioradialis to the wrist, where its pulse is felt lateral to the flexor carpi radialis tendon; crosses the snuffbox and forms the deep palmar arch.', None, None, None, None, 3, 'Radial a.'),
     'ulnar-artery': P('Ulnar artery', 'Larger terminal branch; gives the common interosseous artery, runs with the ulnar nerve under flexor carpi ulnaris, and forms the superficial palmar arch.', None, None, None, None, 3, 'Ulnar a.'),
     'subclavian-vein': P('Subclavian vein', 'Continues the axillary vein over the 1st rib in front of scalenus anterior and joins the internal jugular vein behind the sternoclavicular joint (a common site for central lines).', None, None, None, None, 1, 'Subclavian v.'),
     'axillary-vein': P('Axillary vein', 'Formed by the basilic vein and the brachial veins at teres major; receives the cephalic vein and becomes the subclavian vein at the 1st rib.', None, None, None, None, 2, 'Axillary v.'),
     'cephalic-vein': P('Cephalic vein', 'Superficial vein from the lateral (thumb) side of the dorsal venous network, up the lateral forearm and arm, through the deltopectoral groove to pierce the clavipectoral fascia and join the axillary vein.', None, None, None, None, 2, 'Cephalic v.'),
     'basilic-vein': P('Basilic vein', 'Superficial vein from the medial side of the hand, up the medial forearm; pierces the deep fascia mid-arm and joins the brachial veins to form the axillary vein. Linked to the cephalic vein by the median cubital vein (the usual site for taking blood).', None, None, None, None, 2, 'Basilic v.'),
    }
    parts.update(V)
    L = {
     'apical-nodes': P('Apical axillary nodes', 'At the apex of the axilla; receive all the other axillary groups and drain to the subclavian trunk.', None, None, None, None, 1, 'Apical nodes'),
     'central-nodes': P('Central axillary nodes', 'In the fat at the base of the axilla; the ones felt when the axilla is examined.', None, None, None, None, 1, 'Central nodes'),
     'lateral-nodes': P('Lateral (humeral) axillary nodes', 'Along the axillary vein; drain most of the upper limb.', None, None, None, None, 1, 'Lateral nodes'),
     'anterior-nodes': P('Anterior (pectoral) axillary nodes', 'Along the lateral thoracic vessels; drain most of the breast (about 75% of its lymph) and the front of the trunk.', None, None, None, None, 2, 'Pectoral nodes'),
     'posterior-nodes': P('Posterior (subscapular) axillary nodes', 'Along the subscapular vessels; drain the back of the shoulder and trunk.', None, None, None, None, 1, 'Subscapular nodes'),
     'infraclavicular-nodes': P('Infraclavicular (deltopectoral) nodes', 'Along the cephalic vein in the deltopectoral groove.', None, None, None, None, 1, 'Infraclavicular nodes'),
     'brachial-nodes': P('Brachial nodes', 'Small nodes along the brachial vessels.', None, None, None, None, 1, 'Brachial nodes'),
     'cubital-nodes': P('Cubital (supratrochlear) nodes', 'Above the medial epicondyle beside the basilic vein; drain the medial hand and forearm.', None, None, None, None, 1, 'Cubital nodes'),
    }
    parts.update(L)
    parts['skin'] = P('Skin of the arm', 'Skin and subcutaneous tissue of the right upper limb. Dermatomes run C5 (lateral arm) to T1 (medial arm), with C6 to the thumb, C7 the middle finger and C8 the little finger.', None, 'Superficial veins (cephalic and basilic systems)', 'Supraclavicular, axillary, radial, musculocutaneous, median, ulnar and medial cutaneous nerves', 'Superficial vessels follow the veins to the cubital and axillary nodes', 2, 'Skin')
    G = []
    G.append({'name': 'Skin', 'parts': ['skin']})
    for reg in ('girdle', 'shoulder', 'arm', 'flexor', 'extensor', 'hand'):
        G.append({'name': REGION_NAME[reg], 'parts': groups_m[reg]})
    G.append({'name': 'Tendons', 'parts': tend})
    G.append({'name': 'Nerves', 'parts': list(N)})
    G.append({'name': 'Arteries', 'parts': ['subclavian-artery', 'axillary-artery', 'brachial-artery', 'radial-artery', 'ulnar-artery']})
    G.append({'name': 'Veins', 'parts': ['subclavian-vein', 'axillary-vein', 'cephalic-vein', 'basilic-vein']})
    G.append({'name': 'Lymph nodes', 'parts': list(L)})
    G.append({'name': 'Bones', 'parts': ['clavicle', 'scapula', 'humerus', 'radius', 'ulna'] + CARPALS + ['metacarpals', 'phalanges']})
    G.append({'name': 'Joints and ligaments', 'parts': list(J)})
    G.append({'name': 'Bursae', 'parts': list(BU)})
    return parts, G, groups_m, tend

PARTS, GROUPS, BYREG, TEND = build()
ALLM = [m[0] for m in MUSCLES]
SUPER = [m[0] for m in MUSCLES if m[4] == 's']
NERVES = ['brachial-plexus', 'musculocutaneous-nerve', 'axillary-nerve', 'radial-nerve', 'median-nerve', 'ulnar-nerve']
ARTS = ['subclavian-artery', 'axillary-artery', 'brachial-artery', 'radial-artery', 'ulnar-artery']
VEINS = ['subclavian-vein', 'axillary-vein', 'cephalic-vein', 'basilic-vein']
NODES = ['apical-nodes', 'central-nodes', 'lateral-nodes', 'anterior-nodes', 'posterior-nodes', 'infraclavicular-nodes', 'brachial-nodes', 'cubital-nodes']
JOINTS = ['sc-joint', 'ac-joint', 'shoulder-capsule', 'glenoid-labrum', 'gh-ligaments', 'elbow-capsule', 'ucl-elbow', 'rcl-elbow', 'annular-ligament', 'wrist-capsule', 'palmar-wrist-ligaments', 'dorsal-wrist-ligaments', 'collateral-wrist-ligaments', 'finger-joints']
BURSAE = ['subacromial-bursa', 'subdeltoid-bursa', 'subcutaneous-acromial-bursa', 'coracobrachial-bursa', 'infraspinatus-bursa', 'teres-major-bursa', 'triceps-bursa', 'bicipitoradial-bursa']
NV = NERVES + ARTS + VEINS + NODES
BONES = ['clavicle', 'scapula', 'humerus', 'radius', 'ulna'] + CARPALS + ['metacarpals', 'phalanges']
NV_ABOVE_ELBOW = ['brachial-plexus', 'subclavian-artery', 'subclavian-vein', 'axillary-artery', 'axillary-vein', 'axillary-nerve', 'musculocutaneous-nerve'] + NODES[:7]
FASCIA = ['flexor-retinaculum', 'interosseous-membrane']
SOFT = ALLM + TEND
DEEP_ONLY = [m for m in ALLM if m not in SUPER]
SUPER_T = ['t-' + m for m in SUPER if m in TENDONS]
GIRDLE = BYREG['girdle'] + ['t-' + m for m in BYREG['girdle'] if m in TENDONS] + ['scapula', 'clavicle']
ABOVE_ELBOW = GIRDLE + BYREG['shoulder'] + [m for m in BYREG['arm']] + ['t-' + m for m in BYREG['shoulder'] + BYREG['arm'] if m in TENDONS] + ['humerus']
FRONT = [0, 0.05, 1]; BACK = [0, 0.1, -1]; LAT = [-1, 0.1, 0.25]; UP = [0, 1, 0]

UPPER_LIMB = {
 'name': 'Upper limb', 'short': 'Upper limb', 'icon': '💪', 'model': 'organs/upper-limb.glb?v=1',
 'tagline': 'Shoulder to fingertips in layers: skin, muscles, nerves, vessels, joints and bones',
 'frame': ['scapula', 'humerus', 'radius', 'ulna', 'metacarpals', 'phalanges'],
 'hidden': ['skin'],
 'zoom': 0.8,   # organ zoom multiplies the camera distance (below 1 = closer)
 'planes': [
  # perpendicular to each bone's long axis (principal axis of the app's humerus and radius), below the deltoid insertion and mid-forearm
  {'id': 'arm', 'name': 'Across the arm', 'type': 'axis', 'normal': [-0.3005, -0.9537, -0.0154], 'through': [-0.2451, 1.2254, -0.0099], 'toward': [-0.3005, -0.9537, -0.0154], 'up': [0, 0, 1]},
  {'id': 'forearm', 'name': 'Across the forearm', 'type': 'axis', 'normal': [-0.2011, -0.9757, 0.0866], 'through': [-0.3232, 1.0084, 0.0021], 'toward': [-0.2011, -0.9757, 0.0866], 'up': [0, 0, 1]},
  {'id': 'shoulder', 'name': 'Coronal through the shoulder', 'type': 'axis', 'normal': [0, 0, 1], 'through': 'shoulder-capsule', 'toward': [0, 0, 1], 'up': [0, 1, 0]},
  {'id': 'wrist', 'name': 'Coronal through the wrist', 'type': 'axis', 'normal': [0, 0, 1], 'through': 'capitate', 'toward': [0, 0, 1], 'up': [0, 1, 0]},
 ],
 'steps': [
  {'name': 'Surface of the upper limb', 'text': 'The right upper limb from the front, with the skin intact. Under it run the superficial veins (cephalic on the thumb side, basilic on the little-finger side) and the cubital nodes above the medial epicondyle.', 'cut': False, 'show': ['skin'], 'hide': SOFT + BONES + JOINTS + BURSAE + FASCIA + NERVES + ARTS + ['axillary-vein', 'subclavian-vein'] + NODES[:7], 'view': {'dir': FRONT, 'up': UP}},
  {'name': 'Superficial muscles from the front', 'text': 'Skin removed. Pectoralis major and deltoid meet at the deltopectoral groove (cephalic vein); biceps fills the front of the arm; in the forearm the superficial flexors fan out from the medial epicondyle and brachioradialis and the radial extensors from the lateral side.', 'cut': False, 'hide': NV + JOINTS + BURSAE, 'view': {'dir': FRONT, 'up': UP}},
  {'name': 'Superficial muscles from behind', 'text': 'Trapezius and latissimus dorsi cover the back; deltoid caps the shoulder; triceps fills the back of the arm; extensor digitorum and its neighbours spread from the lateral epicondyle.', 'cut': False, 'hide': NV + JOINTS + BURSAE, 'view': {'dir': BACK, 'up': UP}},
  {'name': 'Deep muscles and the rotator cuff', 'text': 'The superficial layer removed: the rotator cuff (supraspinatus, infraspinatus, teres minor and subscapularis) round the shoulder; coracobrachialis and brachialis in the arm; flexor digitorum superficialis and profundus, flexor pollicis longus and supinator in the forearm; the deep hand muscles.', 'cut': False, 'hide': SUPER + SUPER_T + NV + JOINTS + BURSAE, 'view': {'dir': [-0.4, 0.1, 1], 'up': UP}},
  {'name': 'Nerves and vessels of the whole limb', 'text': 'Muscles made see-through to follow the neurovascular bundles from the root of the neck to the hand: subclavian → axillary → brachial artery dividing at the elbow into radial and ulnar; the brachial plexus giving the musculocutaneous, axillary, radial, median and ulnar nerves; superficial and deep veins and the lymph nodes.', 'cut': False, 'ghost': SOFT, 'hide': JOINTS + BURSAE, 'view': {'dir': [-0.3, 0.05, 1], 'up': UP}},
  {'name': 'Nerves and vessels of the arm', 'text': 'Down the medial side of the arm the brachial artery runs with the median nerve (crossing from lateral to medial in front of the artery) and the ulnar nerve, which leaves it to pass behind the medial epicondyle. The radial nerve spirals behind the humerus; the musculocutaneous nerve runs between biceps and brachialis. The basilic vein dives deep mid-arm; the cephalic vein stays superficial.', 'cut': False, 'ghost': SOFT, 'hide': JOINTS + BURSAE + GIRDLE[:-2], 'focus': ['brachial-artery', 'humerus'], 'view': {'dir': [-0.5, 0.05, 1], 'up': UP}},
  {'name': 'Nerves and vessels of the forearm and hand', 'text': 'The radial artery runs under brachioradialis with the superficial radial nerve to the wrist; the ulnar artery and nerve run together under flexor carpi ulnaris to the pisiform; the median nerve runs down the middle between the superficial and deep flexors into the carpal tunnel. The cephalic and basilic veins start from the back of the hand.', 'cut': False, 'ghost': SOFT, 'hide': JOINTS + BURSAE + ABOVE_ELBOW + NV_ABOVE_ELBOW, 'focus': ['radial-artery', 'ulnar-artery', 'radius', 'ulna'], 'view': {'dir': [-0.2, 0.05, 1], 'up': UP}},
  {'name': 'Axilla and brachial plexus', 'text': 'Pectoralis major and minor see-through. The cords of the plexus are named for where they lie round the second part of the axillary artery, behind pectoralis minor; the axillary vein lies in front and medial; the five groups of axillary nodes sit in the fat.', 'cut': False, 'ghost': ['pectoralis-major', 'pectoralis-minor', 'deltoid', 'coracobrachialis', 'biceps-brachii', 'subscapularis', 'serratus-anterior', 'latissimus-dorsi', 'teres-major', 't-pectoralis-major', 't-pectoralis-minor'], 'hide': JOINTS + BURSAE + ['trapezius', 't-trapezius'], 'focus': ['brachial-plexus', 'axillary-artery', 'axillary-vein', 'apical-nodes', 'central-nodes', 'anterior-nodes', 'posterior-nodes'], 'view': {'dir': [-0.25, -0.25, 1], 'up': UP}},
  {'name': 'Cubital fossa', 'text': 'In front of the elbow, from lateral to medial: biceps tendon, brachial artery (dividing into radial and ulnar), median nerve (TAN). The radial nerve lies under brachioradialis at the lateral edge. The median cubital vein crosses the roof.', 'cut': False, 'ghost': ['brachioradialis', 'pronator-teres', 'flexor-carpi-radialis', 'palmaris-longus', 'flexor-carpi-ulnaris', 'extensor-carpi-radialis-longus', 'brachialis', 't-pronator-teres', 't-palmaris-longus'], 'hide': JOINTS + BURSAE[:6], 'focus': ['biceps-brachii', 't-biceps-brachii', 'brachial-artery', 'cubital-nodes', 'bicipitoradial-bursa'], 'view': {'dir': FRONT, 'up': UP}},
  {'name': 'Arm in cross-section', 'text': 'Across the middle of the arm: the front compartment (biceps, brachialis, coracobrachialis; musculocutaneous nerve) and the back compartment (triceps) separated by the humerus and intermuscular septa; the brachial artery with the median nerve medially, the radial nerve behind the bone.', 'cut': True, 'plane': 0, 'hide': ['skin'] + JOINTS + BURSAE + GIRDLE + BYREG['shoulder'] + ['t-' + m for m in BYREG['shoulder'] if m in TENDONS] + ['brachial-plexus', 'subclavian-artery', 'subclavian-vein', 'axillary-artery', 'axillary-vein', 'axillary-nerve'] + NODES[:6], 'focus': ['humerus', 'biceps-brachii', 'triceps-brachii', 'brachialis'], 'zoom': 1.5},
  {'name': 'Forearm in cross-section', 'text': 'Across the forearm: the radius and ulna joined by the interosseous membrane; flexors in front in three layers with the median and ulnar nerves; extensors behind; the radial and ulnar arteries under brachioradialis and flexor carpi ulnaris.', 'cut': True, 'plane': 1, 'hide': ['skin'] + JOINTS + BURSAE + ABOVE_ELBOW + NV_ABOVE_ELBOW, 'focus': ['radius', 'ulna', 'flexor-digitorum-superficialis', 'extensor-digitorum'], 'zoom': 1.5},
  {'name': 'Shoulder joint', 'text': 'Muscles removed. The glenohumeral joint: a large humeral head on a shallow glenoid deepened by the labrum, in a loose capsule thickened in front by the glenohumeral ligaments; the subacromial bursa lies under the acromion. The acromioclavicular and sternoclavicular joints complete the shoulder girdle.', 'cut': False, 'hide': SOFT + NV + FASCIA, 'ghost': ['shoulder-capsule'], 'focus': ['shoulder-capsule', 'subacromial-bursa', 'ac-joint', 'glenoid-labrum', 'clavicle'], 'view': {'dir': [-0.35, 0.15, 1], 'up': UP}},
  {'name': 'Shoulder in coronal section', 'text': 'A coronal cut through the joint: the humeral head in the glenoid, the labrum at the rim, the capsule, and the subacromial and subdeltoid bursae between the cuff and the acromion and deltoid.', 'cut': True, 'plane': 2, 'hide': ['skin'] + NV + ['latissimus-dorsi', 'serratus-anterior', 'rhomboid-major', 'rhomboid-minor', 'levator-scapulae', 't-latissimus-dorsi', 't-rhomboid-major'], 'focus': ['shoulder-capsule', 'subacromial-bursa', 'glenoid-labrum', 'ac-joint']},
  {'name': 'Elbow and forearm joints', 'text': 'The elbow capsule (see-through) with the ulnar and radial collateral ligaments and the annular ligament round the radial head; the interosseous membrane between the forearm bones.', 'cut': False, 'hide': SOFT + NV + BURSAE, 'ghost': ['elbow-capsule'], 'focus': ['elbow-capsule', 'ucl-elbow', 'annular-ligament', 'rcl-elbow'], 'view': {'dir': [0.4, 0.05, 1], 'up': UP}},
  {'name': 'Wrist and hand', 'text': 'Bones and ligaments of the wrist and hand: the proximal carpal row (scaphoid, lunate, triquetrum, pisiform) and distal row (trapezium, trapezoid, capitate, hamate), the flexor retinaculum roofing the carpal tunnel, and the capsules and collateral ligaments of the finger joints.', 'cut': False, 'hide': SOFT + NV + BURSAE + ['interosseous-membrane'], 'focus': ['capitate', 'scaphoid', 'hamate', 'metacarpals', 'flexor-retinaculum'], 'view': {'dir': FRONT, 'up': UP}},
  {'name': 'Wrist in coronal section', 'text': 'A coronal cut through the carpus: the two rows of carpal bones with the capitate at the centre, the radius meeting the scaphoid and lunate at the wrist joint, the finger flexor tendons and flexor retinaculum in front, and the thenar and hypothenar muscles either side.', 'cut': True, 'plane': 3, 'hide': ['skin'] + NV_ABOVE_ELBOW + ABOVE_ELBOW + BURSAE, 'focus': CARPALS + ['flexor-retinaculum'], 'zoom': 1.1},
  {'name': 'Bones of the upper limb', 'text': 'The skeleton of the limb: clavicle and scapula (shoulder girdle), humerus, radius and ulna, 8 carpals, 5 metacarpals and 14 phalanges.', 'cut': False, 'hide': SOFT + NV + BURSAE + JOINTS + FASCIA, 'view': {'dir': FRONT, 'up': UP}},
 ],
 'groups': GROUPS,
 'parts': PARTS,
 'supply': {
  'arterial': 'Subclavian artery → axillary artery (from the outer border of the 1st rib) → brachial artery (from the lower border of teres major) → radial and ulnar arteries in the cubital fossa → superficial (mainly ulnar) and deep (mainly radial) palmar arches → digital arteries. Rich anastomoses round the scapula and the elbow keep the limb supplied if the main trunk is tied.',
  'pathway': ['Subclavian artery', 'Axillary artery', 'Brachial artery', 'Radial + ulnar arteries', 'Palmar arches', 'Digital arteries'],
  'venous': 'Deep veins pair with the arteries (venae comitantes). Superficial: dorsal venous network of the hand → cephalic vein (lateral, to the axillary vein) and basilic vein (medial, joining the brachial veins to form the axillary vein), linked by the median cubital vein. Axillary → subclavian → brachiocephalic vein.',
  'nerve': 'Brachial plexus (C5–T1). Musculocutaneous: front of arm. Axillary: deltoid, teres minor. Radial: all extensors of arm and forearm. Median: most forearm flexors, thenar muscles, lateral two lumbricals. Ulnar: flexor carpi ulnaris, medial half of profundus, most small hand muscles.',
  'lymph': 'Superficial lymphatics follow the cephalic vein (to infraclavicular and apical nodes) and the basilic vein (to cubital and lateral axillary nodes); deep lymphatics follow the arteries. All drain to the axillary nodes, then the subclavian trunk.',
  'notInModel': 'Not drawn: extensor carpi ulnaris (absent from the source model), the palmar arches, profunda brachii and interosseous arteries, the brachial veins and median cubital vein, cutaneous nerves, the carpal tunnel contents as separate tendons, and the deep fascia. They are described in the text.',
 },
 'about': 'The right upper limb assembled from the models in the 3D Anatomy body: BodyParts3D bones, muscles, tendons and ligaments; Z-Anatomy joint capsules, ligaments, bursae, nerves and lymph nodes; limb vessels as fitted in the app; MakeHuman skin.',
 'credit': 'Bones, muscles, tendons, flexor retinaculum and interosseous membrane: BodyParts3D, © The Database Center for Life Science (CC BY-SA 2.1 JP). Joint capsules, ligaments, bursae, nerves, lymph nodes and axillary/brachial/forearm vessels: Z-Anatomy (CC BY-SA 4.0), as fitted in the app; subclavian vessels from the app body. Skin: MakeHuman (CC0).',
}
# A plane picked from its button frames and clears the view like the step that uses it.
for _st in UPPER_LIMB['steps']:
    if _st.get('cut') and _st.get('focus'):
        _pl = UPPER_LIMB['planes'][_st.get('plane', 0)]
        _pl.setdefault('focus', _st['focus']); _pl.setdefault('hide', [h for h in _st.get('hide', []) if h != 'skin'])
        if _st.get('zoom'): _pl.setdefault('zoom', _st['zoom'])


def spec_upper_limb():
    """Build rules for organs.spec.json (written by make_spec_regions.py)."""
    M = '@repo/models/'
    parts = [{'id': 'skin', 'match': '^ul_skin_R$', 'file': 'data/upper_limb.json', 'color': '#e2b79c', 'cap': False}]
    for (pid, name, mesh, reg, *_r) in MUSCLES:
        parts.append({'id': pid, 'match': f'^m_{mesh}_R$', 'color': REGION_COLOR[reg], 'cap': True, 'rough': 0.75})
    for t in TENDONS:
        parts.append({'id': 't-' + t, 'match': f'^t_{t}_R$', 'color': '#eee3cb', 'cap': True, 'rough': 0.6})
    bone = '#ece2cc'
    for b in ('clavicle', 'scapula', 'humerus', 'radius', 'ulna'):
        parts.append({'id': b, 'match': f'^b_{b}_R$', 'color': bone, 'cap': True})
    for c in CARPALS:
        parts.append({'id': c, 'match': f'^b_hand-bones_R__{c}$', 'color': '#e6dcc4', 'cap': True})
    parts.append({'id': 'metacarpals', 'match': '^b_hand-bones_R__metacarpal-', 'color': bone, 'cap': True})
    parts.append({'id': 'phalanges', 'match': '^b_hand-bones_R__.*phalanx', 'color': '#e9dfc8', 'cap': True})
    lig = '#cfd6cf'
    J = {'sc-joint': 'sternoclavicular_joint_capsule', 'ac-joint': 'acromioclavicular_joint_capsule', 'shoulder-capsule': 'glenohumeral_joint_capsule',
         'glenoid-labrum': 'glenoid_labrum', 'gh-ligaments': '(middle|inferior)_glenohumeral_ligament', 'elbow-capsule': 'elbow_joint_capsule',
         'ucl-elbow': 'ulnar_collateral_ligament_of_elbow', 'rcl-elbow': 'radial_collateral_ligament_of_elbow', 'annular-ligament': 'annular_ligament_of_radius',
         'wrist-capsule': 'radiocarpal_joint_capsule', 'palmar-wrist-ligaments': '(radiate_carpal|radioscaphocapitate|ulnolunate|ulnotriquetral|pisotriquetral|palmar_carpometacarpal)_ligaments?',
         'dorsal-wrist-ligaments': '(dorsal_radiocarpal|dorsal_intercarpal|dorsal_carpometacarpal)_ligaments?', 'collateral-wrist-ligaments': '(radial|ulnar)_collateral_ligament_of_wrist|scaphotrapeziotrapezoidal_ligament',
         'finger-joints': '(metacarpophalangeal_joint_capsules|collateral_metacarpophalangeal_ligaments|proximal_interphalangeal_joint_capsules_hand|distal_interphalangeal_joint_capsules_hand|collateral_interphalangeal_ligaments_hand|palmar_interphalangeal_ligaments|deep_transverse_metacarpal_ligament)'}
    for k, rx in J.items():
        r = {'id': k, 'match': f'^zj_({rx})_r_1$', 'color': lig, 'cap': True, 'rough': 0.7}
        if k in ('shoulder-capsule', 'elbow-capsule', 'wrist-capsule'): r['opacity'] = 0.75
        parts.append(r)
    parts.append({'id': 'flexor-retinaculum', 'match': '^f_flexor-retinaculum_R$', 'color': lig, 'cap': True})
    parts.append({'id': 'interosseous-membrane', 'match': '^f_interosseous-membrane-forearm_R$', 'color': lig, 'cap': False})
    BU = {'subacromial-bursa': 'subacromial_bursa', 'subdeltoid-bursa': 'subdeltoid_bursa', 'subcutaneous-acromial-bursa': 'subcutaneous_acromial_bursa',
          'coracobrachial-bursa': 'coracobrachial_bursa', 'infraspinatus-bursa': 'subtendinous_bursa_of_infraspinatus', 'teres-major-bursa': 'subtendinous_bursa_of_teres_major',
          'triceps-bursa': 'subtendinous_bursa_of_triceps_brachii', 'bicipitoradial-bursa': 'bicipitoradial_bursa'}
    for k, nm in BU.items():
        parts.append({'id': k, 'match': f'^zj_{nm}_r_1$', 'color': '#9cc3e4', 'opacity': 0.8, 'cap': True})
    nerve = '#f1c94a'
    parts.append({'id': 'brachial-plexus', 'match': '^ul_brachial_plexus_R$', 'file': 'data/upper_limb.json', 'color': nerve, 'rough': 0.5})
    for k, nm in (('musculocutaneous-nerve', 'musculocutaneous'), ('axillary-nerve', 'axillary'), ('radial-nerve', 'radial'), ('median-nerve', 'median'), ('ulnar-nerve', 'ulnar')):
        parts.append({'id': k, 'match': f'^zn_{nm}_r$', 'color': nerve, 'rough': 0.5})
    art, vein = '#d43a40', '#3f63c8'
    parts.append({'id': 'subclavian-artery', 'match': '^subclavian_artery_R$', 'color': art, 'rough': 0.45})
    for k in ('axillary', 'brachial', 'radial', 'ulnar'):
        parts.append({'id': f'{k}-artery', 'match': f'^{k}_artery_R$', 'color': art, 'rough': 0.45})
    parts.append({'id': 'subclavian-vein', 'match': '^subclavian_vein_R$', 'color': vein, 'rough': 0.45})
    for k in ('axillary', 'cephalic', 'basilic'):
        parts.append({'id': f'{k}-vein', 'match': f'^{k}_vein_R$', 'color': vein, 'rough': 0.45})
    node = '#8fbf6a'
    for k, nm in (('apical-nodes', 'apical_axillary'), ('central-nodes', 'central_axillary'), ('lateral-nodes', 'lateral_axillary'), ('anterior-nodes', 'anterior_axillary'),
                  ('posterior-nodes', 'posterior_axillary'), ('infraclavicular-nodes', 'infraclavicular'), ('brachial-nodes', 'brachial'), ('cubital-nodes', '(cubital|supratrochlear)')):
        parts.append({'id': k, 'match': f'^zj_{nm}_nodes_r_1$', 'color': node, 'cap': True})
    sources = [
     {'json': 'data/upper_limb.json'},
     {'file': M + 'anatomyverse-limbs.glb', 'only': '_R$|_R__'},
     {'file': M + 'zanatomy-joints-upper.glb', 'only': '_r_1$'},
     {'file': M + 'zanatomy-bursae.glb', 'only': '_r_1$'},
     {'file': M + 'zanatomy-nerves-r2.glb', 'only': '^zn_(musculocutaneous|axillary|radial|median|ulnar)_r$'},
     {'file': M + 'anatomyverse-limbsupply-r2.glb', 'only': '^(axillary|brachial|radial|ulnar)_artery_R$|^(axillary|cephalic|basilic)_vein_R$'},
     {'file': M + 'anatomyverse-organs.glb', 'only': '^subclavian_(artery|vein)_R$'},
     {'file': M + 'zanatomy-lymph-upper.glb', 'only': '_r_1$'},
    ]
    return {'sources': sources, 'simplify': {'ratio': 0.7, 'error': 0.0008}, 'parts': parts}
