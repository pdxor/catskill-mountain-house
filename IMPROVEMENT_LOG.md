# Nightly improvement log

## December 9, 2026 — piazza close-ups and material detail

Inspected the live arrival, exterior piazza, dining room and regional views on desktop and emulated phone. Compared the piazza with the published historical photograph (Courtney Allen, 2014, figure 9). Initial Git working tree was clean.

### Delivered

- Two close-up camera destinations: walk between the columns and look up at the capitals. They are available after selecting The piazza.
- Blender MCP pass added lower rails, turned baluster details, return railings, stair handrails/spindles and a timber soffit. These proportions remain inferred from the photograph.
- Applied UV-mapped Brown Planks 03 by Rob Tuytel / Poly Haven (CC0), using 1K color and normal images. Representative material, not a capture of original hotel timber. Source and rights are in the public provenance manifest and site notes.
- Packed the new images in the editable Blender file. GLB grew from 2.51 MB to 4.01 MB; details add two meshes rather than hundreds of web draw calls.
- Added the user-supplied Jon Palmer lecture to the archive, linked to 32:07, where the automatic transcript describes the remodeled 13-column facade. The transcript was retrieved through the browser's YouTube transcript export. No video frames or full transcript are republished.

### Verification

Production build passed. Local browser checks passed at 1440 × 1000 and emulated 390 × 844, including both new camera destinations, the original four destinations, dialogs and tree toggle. No page errors, failed local asset responses or horizontal overflow. Before images: `evidence/nightly-2026-12-09/before/`; after images and JSON results retained locally. Physical-device performance was not measured.

### Next priorities

1. Review visual slides in the user-supplied lecture, especially around 31:30–32:30; identify source photographs and dates before deriving geometry. Auto-captions are a discovery aid, not reliable dimensional evidence.
2. Refine the currently simplified Corinthian/acanthus capitals against the piazza photograph. The new camera intentionally makes remaining simplifications easy to assess.
3. Check plank direction, painted versus exposed timber and railing profiles against dated close-up images. Current wood color/aging remains interpretive.
4. Investigate verified enclosed-interior photographs; do not substitute Hotel Kaaterskill or Overlook Mountain House.

Video: https://www.youtube.com/watch?v=1-1WuPo_wfc
Piazza reference: https://www.pioneeramerica.org/past2014/past2014artallen.html
Texture: https://polyhaven.com/a/brown_planks_03

### Published verification and additional video lead

Commit `94b8c68` is pushed. Netlify deploy `6b19fb5eab5c119304959a00` is ready, and the same six-view desktop/mobile checks passed against the live URL.

The lecture at 1:10:53 discusses a photograph taken from an upstairs bedroom, attributed in the talk to Roland Van Zandt. The corresponding slide was inspected in the YouTube player at 1:10:56; the projected image is small, so treat it as a promising window/interior-view lead, not a dimensionally usable reference yet. Seek the original photograph before modeling a bedroom from it. Link: https://www.youtube.com/watch?v=1-1WuPo_wfc&t=4253s
