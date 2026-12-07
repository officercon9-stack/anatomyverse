# Levator ani retirement evidence
- `pf_393_L0.json`: default scene. Scene scan finds 0 old meshes (m_/t_pelvic-floor-muscles_{L,R}) and 12 new ones.
- `pf_393_L1.json`: hidden fallback `localStorage av.legacyPelvicFloor=1`. The 4 old meshes are drawn again, 12 new ones still present.
- `iso_*` screenshots: isolation of `pelvic-floor-muscles`, `-left`, `-right`, `pubococcygeus-left`, `coccygeus-right`.
- Before state: `git show 8515eae` tree = old + new meshes drawn together (4 old + 12 new in the scene scan).
