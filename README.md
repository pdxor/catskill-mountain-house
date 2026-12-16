# Catskill Mountain House

A browser-based historical reconstruction around 1900, made with Blender MCP and Three.js. Real elevation and modern satellite imagery cover roughly 3.6 × 3.2 km around Pine Orchard. Inspired by the Metta Earth / Big Hollow Green landscape pipeline and the Windham digital twin.

## Explore

Four camera experiences: the hotel, the elevated piazza, an interpretive dining room and the regional escarpment. Drag to orbit, scroll to zoom; touch gestures supported. The archive and source notes distinguish historical evidence from inferred details. Tree visibility can be toggled on desktop.

## Build

```sh
npm ci
npm run dev
npm run build
```

`npm test` runs desktop and mobile Chrome checks against localhost:5188 (override with TEST_URL). Requires Chrome installed. Production is static `dist/`; no API keys required. Netlify configuration is included; `.netlify/` is excluded from Git.

## Source assets

- `catskill-mountain-house.blend`: editable Blender source.
- `scripts/build_scene.py`: reproducible Blender geometry, terrain and GLB export. Update its root path when moving the project; execute through Blender MCP.
- `scripts/fetch_terrain.py`: terrain and imagery acquisition, adapted from the Windham twin.
- `scripts/forest.py`: deterministic tree placement adapted from Windham.
- `scripts/blender_forest.py`: add those tree placements to the editable Blender scene and pack imagery.
- `scripts/refine_capitals.py`: apply the December 10 photo-informed capital refinement after the piazza pass.
- `scripts/refine_piazza.py`: apply the December 9 evening detail and texture pass after the base model/forest; run against the saved scene through Blender MCP.
- `IMPROVEMENT_LOG.md`: nightly changes, evidence, and next priorities, including the user-supplied historian lecture.
- `public/assets/hotel.glb`, `terrain.glb`: browser assets.
- `public/assets/provenance.json`: sources, attribution and uncertainty.

The 286-foot frontage and courtyard arrangement are interpreted from the published plan. Exterior photos inform the colonnade, windows, shutters and raised central roofline. Interiors are interpretive, not scans; no independently verified enclosed-interior photograph was found. A historical piazza photograph and floor plan are linked in the archive. A magazine dining-room photograph is listed only as an unconfirmed lead.

Terrain uses Mapzen Terrarium / AWS Open Data. Satellite attribution: Esri, Maxar, Earthstar Geographics and the GIS User Community. A small foundation pad is authored; model placement is approximate. Trees use present-day canopy colors and do not claim a historic planting inventory. Contemporary imagery and reconstructed architecture deliberately represent different dates. See the source manifest before reusing third-party material.

The two historical photographs are from the Library of Congress Detroit Publishing collection, which lists no known restrictions on publication: https://www.loc.gov/pictures/item/2016810546/.

- `scripts/refine_shafts.py` — December 11 recessed flute and molded base pass; run after the capital refinement.

- `scripts/refine_dining_lights.py` — December 12 interpretive fixture connections; run after shaft refinement.

- `scripts/refine_deck_uv.py` — December 13 deck texture orientation; run after the dining fixture pass.

- `scripts/refine_shutters.py` — December 14 piazza shutter relief; run after the deck UV pass.

- `scripts/refine_window_clearance.py` — December 15 front window opening clearance; run after the shutter pass.
