#!/usr/bin/env node
/* Meshopt-compress a GLB (EXT_meshopt_compression, level high): same nodes, names, materials and triangles;
 * positions move by at most a few micrometres (checked: 0.006 mm worst case over 66 files, 12 Dec 2026).
 * The viewer already decodes meshopt (GLTFLoader.setMeshoptDecoder). Give the output a new file name and point
 * the asset list at it, so the service worker's cache-first model URLs cannot serve the old file.
 *   node source/meshopt_compress.mjs in.glb out.glb     (NODE_PATH with @gltf-transform/* and meshoptimizer) */
import fs from 'node:fs';import { NodeIO } from '@gltf-transform/core';import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { meshopt, dequantize } from '@gltf-transform/functions';import { MeshoptDecoder, MeshoptEncoder } from 'meshoptimizer';
await MeshoptDecoder.ready;await MeshoptEncoder.ready;
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.decoder':MeshoptDecoder,'meshopt.encoder':MeshoptEncoder});
const [inp,out]=process.argv.slice(2);const doc=await io.read(inp);
await doc.transform(dequantize(),meshopt({encoder:MeshoptEncoder,level:'high'}));await io.write(out,doc);
console.log(fs.statSync(inp).size,fs.statSync(out).size);
