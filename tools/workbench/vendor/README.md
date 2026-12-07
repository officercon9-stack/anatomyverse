# Vendored libraries (development tool only)

These files are used by the asset preview workbench, which is a development
tool. **They are not part of the app and are not shipped to users** — nothing
in `tools/` is copied into the web build or the Android package.

- `three/` — three.js r170, MIT licence (`three/LICENSE`), from the npm package
  `three@0.170.0`. Only the module build, the GLTF loader, OrbitControls, the
  meshopt decoder and BufferGeometryUtils are kept.

Vendored rather than loaded from a CDN so the workbench and its headless
screenshot runs work without network access.
