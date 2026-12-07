# Manual downloads

Files this environment could not fetch. Download each one from the page
below, put it at the destination path, then run
`python3 pipeline/acquire.py verify` to record its checksum.

## bodyparts3d-2.1-release — BodyParts3D 2.1 STL release (upstream of the limb and organ meshes)

| | |
|---|---|
| source | bodyparts3d |
| page | https://lifesciencedb.jp/bp3d/ |
| file | `BodyParts3D 2.1 STL archive` |
| licence page | https://creativecommons.org/licenses/by-sa/2.1/jp/deed.en |
| put it at | `/root/acq/downloads/bodyparts3d/bp3d-2.1.zip` |
| status | manual-download-required |
| why | lifesciencedb.jp is refused by this environment's outbound proxy (403). The meshes already in the app came from this release; re-download is only needed to re-derive them. |

