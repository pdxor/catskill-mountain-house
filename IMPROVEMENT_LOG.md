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


## December 10, 2026 — Corinthian capital refinement

Initial Git working tree was clean. Inspected the live exterior, dining room, promenade and capital close-ups, then compared the capitals with Courtney Allen (2014), figure 9, the historical piazza photograph: https://www.pioneeramerica.org/past2014/past2014artallen.html .

Blender MCP replaced 130 isolated primitive capital components with thirteen instances of one shared mesh. Each has two tiers of curved acanthus leaves, paired scrolls, bell and neck moldings and a concave-sided abacus. The exact carving, profiles and dimensions remain interpretive; the camera description and provenance explicitly say so. Preserved the existing CC0 real timber color and normal textures. No additional image rights are asserted. Reproducible script: scripts/refine_capitals.py.

Hotel GLB is 4,040,640 bytes, an increase of 29,820 bytes. Export inspection confirms thirteen capital nodes share one mesh and both timber images remain embedded. Production build and git diff whitespace checks passed. Six-view local browser checks passed on desktop and emulated phone, including dining, promenade and capitals, dialogs and tree toggle: no page errors or horizontal overflow. Visually reviewed both capital close-ups. Physical-device performance was not measured. Before/after screenshots and export checks are retained locally under evidence/nightly-2026-12-10/.

Next priorities: obtain the original upstairs-bedroom/window photograph identified by Jon Palmer at 1:10:53 in the user-supplied video; refine shaft fluting and painted timber appearance against dated photographs; review the published floor plan before further interior changes.

### Published verification

Commit 045b24d pushed to GitHub. Netlify production deploy 6b1b4e2b59af54e0ca31432b is ready. All six views passed live desktop and emulated-phone browser checks, with no page errors, failed site assets or overflow. Published hotel GLB is byte-identical to the tested local export (SHA-256 4ef95ec18841e5ea2cb72d790768ec36822b76d285029b96d01c8a9c3faf371c). Live evidence retained in evidence/nightly-2026-12-10/live/.

## December 11, 2026 — recessed fluting and layered column bases

Initial Git status was clean. Opened the production twin through its six camera destinations on desktop and emulated phone. Visually inspected promenade and dining close-ups, comparing the promenade with the 1897 piazza photograph (Courtney Allen 2014, figure 9). Also reviewed figure 8 ground-floor sketch, including the front dining room and lounge, before retaining the existing interpretive interior. Source: https://www.pioneeramerica.org/past2014/past2014artallen.html .

Blender MCP replaced 208 raised flute strips, thirteen faceted shafts and thirteen simple base rings with thirteen instances of shared recessed-flute and molded-base geometry. Grooves terminate softly and follow the shaft taper; layered circular moldings sit on the existing square plinths. The modeled 24 flutes, depths, profiles and taper are inferred, not measured from the photograph. Provenance and promenade text make that distinction explicit. Existing CC0 Poly Haven real timber maps remain embedded; no new photographic texture or historical material match is claimed. Reproducible pass: scripts/refine_shafts.py.

Export: 3,913,592 bytes, 127,048 bytes smaller than yesterday. Thirteen shafts share one 3,168-vertex mesh; thirteen refined capitals and both timber images remain present. Web rendering reports 44 draw calls with trees on (previously 31), a modest cost for shared geometry; physical phone performance is unmeasured.

Production build and whitespace checks passed. Six destinations, archive/source dialogs and tree toggle passed local desktop 1440 x 1000 and emulated phone 390 x 844 checks, with no page errors, failed site assets or horizontal overflow. Reviewed the changed promenade on both screen sizes and the capital connection on desktop. Before/after screenshots and export report: evidence/nightly-2026-12-11/. An initial local test failed because the npm wrapper misrouted the port argument; restarting Vite directly on 5188 resolved it.

Next priorities: locate the original Van Zandt upstairs-window photograph from the user's lecture; improve chandelier construction in the interpretive dining room (current candles lack connecting arms); compare piazza plank orientation and painted finishes against dated photographs.

### Published verification

Commit bff8cb4 pushed. Netlify production deploy 6b1c9e7da4d64c35cc549e8a is ready. The published hotel model is byte-identical to the tested export. All six camera views passed on the live site at desktop and emulated-phone sizes with no browser errors, failed site assets or overflow. Live screenshots and results are archived under evidence/nightly-2026-12-11/live/.

## December 12, 2026 — complete interpretive dining fixtures and fly-in

Initial Git status was clean. Opened the live twin through six destinations on desktop and emulated phone, reviewed dining and promenade close-ups, and compared the existing room position with the published ground-floor sketch (Courtney Allen 2014, figure 8). The room follows the dining-side arrangement; no plan detail verifies the fixtures. The piazza remains informed by figure 9. Source: https://www.pioneeramerica.org/past2014/past2014artallen.html .

Blender MCP added thirty curved connecting arms, sockets, central hubs and ceiling mounts to the five existing illustrative six-arm fixtures. This fixes visually disconnected candle forms. One added mesh keeps the pass to one extra draw call. Added an Inspect the chandelier fly-in under Inside the hotel, with wider phone framing and explicit inferred-design wording. Fixture type, fuel, layout, finish and dimensions are unverified; no historical interior match is claimed. Existing real CC0 timber color and normal images remain embedded.

A new archival lead is a Catskill Mountain House dinner menu cataloged as 1900 and attributed to the NYPL Buttolph Collection by GetArchive: https://nypl.getarchive.net/media/dinner-held-by-catskill-mountain-house-at-new-york-hotel-51d475 . Its page labels it CC0/public domain, but direct image acquisition returned HTTP 403. No menu texture was imported or published. Locate the primary NYPL record and accessible scan before using it. Search results for Overlook Mountain House and modern rentals were excluded as evidence.

Export checks confirm thirteen capitals, thirteen shafts, both timber images and the single fixture-connection mesh. Hotel GLB: 4,320,164 bytes (+406,572). Added geometry: 9,720 vertices; rendering reports 45 draw calls with trees on. Physical-device performance was not measured. Reproducible pass: scripts/refine_dining_lights.py.

Next priorities: obtain the primary NYPL menu scan for a historically grounded table detail; locate the original Van Zandt upstairs-window photograph; verify interior fixtures against an identified photograph before claiming greater historical fidelity.

### Local verification

Build and whitespace checks passed. Seven-view browser checks passed at desktop 1440 x 1000 and emulated phone 390 x 844, including the new chandelier view, archive/source dialogs and tree toggle. No browser errors, failed site assets or horizontal overflow. Reviewed the dining overview and desktop/phone fixture close-ups; widened phone framing after the first visual pass. Before/after screenshots and export report retained in evidence/nightly-2026-12-12/.

### Published verification

Commit d60fb1e pushed. Netlify production deploy 6b1def03dc30d0ecc6471084 is ready. Published hotel GLB is byte-identical to the tested local export. All seven destinations passed live desktop and emulated-phone browser checks, with no page errors, failed site assets or overflow. Live evidence retained under evidence/nightly-2026-12-12/live/.

## December 13, 2026 — transverse piazza boards and sharper material sampling

Initial Git status was clean. Opened all seven live destinations on desktop and emulated phone. Reviewed the promenade and dining close-ups, the published ground-floor sketch and the 1897 piazza photograph (Courtney Allen 2014, figures 8–9). The photograph shows floorboards crossing the promenade; the prior material ran lengthwise. Source: https://www.pioneeramerica.org/past2014/past2014artallen.html .

Blender MCP corrected the upper deck face's four UV corners to (northing, -easting), so the existing photographic timber runs across the piazza. Script asserts the deck bounds and verifies every other UV is unchanged. Geometry, ceiling orientation and interior floor registration are preserved. The image remains Brown Planks 03 by Rob Tuytel / Poly Haven (CC0): https://polyhaven.com/a/brown_planks_03 ; rights: https://polyhaven.com/license . One-metre repeat, board width, color and aging are interpretive; the real material image is not original hotel timber. Updated the public provenance registration and promenade description.

Added hardware-capped anisotropic filtering (maximum 8) to hotel color and normal textures for clearer grazing-angle views. No extra image downloads, geometry or draw calls. Model remains 4,320,164 bytes and retains thirteen capitals, thirteen shafts, the dining-fixture assembly and both timber images. Reproducible pass: scripts/refine_deck_uv.py, after the dining-fixture pass.

Build and whitespace checks passed. Seven-view local desktop 1440 x 1000 and emulated-phone 390 x 844 checks passed, including dialogs and tree toggle, without page errors, failed site assets or overflow. Reviewed the corrected promenade on both screen sizes. Before/after screenshots and export report are retained under evidence/nightly-2026-12-13/. Physical phone performance was not measured.

Next priorities: obtain the primary NYPL menu scan; locate an original Van Zandt interior/window photograph; compare window sash and shutter detail with dated exterior images.

### Published verification

Commit 637890f pushed. Netlify production deploy 6b1f416a1f7cdb148591057a is ready. Published hotel GLB is byte-identical to the tested local export. All seven live destinations passed desktop and emulated-phone checks with no browser errors, failed site assets or overflow. Live screenshots and results are retained in evidence/nightly-2026-12-13/live/.

## December 14, 2026 — piazza shutter relief and exterior sash repair

Initial Git status was clean. Opened all seven existing live destinations at desktop and emulated-phone sizes, reviewing promenade and dining close-ups. Compared the window/shutter forms with the existing LOC east-facade photograph and the 1897 piazza image; reviewed the published ground-floor sketch for the room/piazza relationship. Sources: https://www.loc.gov/pictures/item/2016810546/ and https://www.pioneeramerica.org/past2014/past2014artallen.html (figures 8–9).

Blender MCP added frame stiles, three rails and twenty angled louver strips to each of thirty existing piazza-level shutter panels. The new Inspect the shutters camera exposed an older defect: exterior sash bars were behind the glazing and gaps remained beside the frames. Added jamb infill and front-facing sash bars at fifteen piazza window openings. Retained original interior-facing bars and all prior scene work. Added three material-batched meshes, rather than hundreds of individual draw calls. Slat count, depth, angle, green color, sash layout and dimensions remain inferred; other elevations retain simplified shutters. No new photographic texture is claimed. Existing real CC0 timber images and corrected deck UVs are preserved.

The new fly-in is under The piazza; its phone framing is wider and the three detail buttons fit the phone layout. Updated provenance labels the interpretation. Reproducible pass: scripts/refine_shutters.py, after refine_deck_uv.py. Export is 4,886,044 bytes (+565,880), with thirteen capitals, thirteen shafts, dining-fixture assembly and both timber images confirmed present. Physical-device performance remains unmeasured.

Next priorities: verify sash pane counts from a higher-resolution original before refining the other elevations; find the primary NYPL menu image and original Van Zandt interior/window photograph.

### Local verification

Build and whitespace checks passed. Eight-view desktop 1440 x 1000 and emulated-phone 390 x 844 checks passed, including the new shutter camera, dialogs and tree toggle. No browser errors, failed site assets or horizontal overflow. Visually reviewed the final shutter close-ups on both sizes after repairing the sash and widening the phone framing. Rendering reports 48 draw calls with trees on. Before/after screenshots and export report retained in evidence/nightly-2026-12-14/.

### Published verification

Commit 6c4dc97 pushed. Netlify production deploy 6b20912995ecf2b6a53ae2d0 is ready. Published hotel GLB is byte-identical to the tested export. All eight destinations passed live desktop and emulated-phone checks with no browser errors, failed site assets or overflow. Live evidence retained in evidence/nightly-2026-12-14/live/.

## December 15, 2026 — clear the piazza-level glazing

Initial Git status was clean. Opened all eight live destinations, inspected shutter, promenade and dining views, and reviewed the existing LOC east-facade image and published floor plan. The shutter close-up exposed a remaining model defect: continuous header/sill wall bands overlapped the glass, leaving a conspicuous blank strip over the upper panes. Sources remain https://www.loc.gov/pictures/item/2016810546/ and https://www.pioneeramerica.org/past2014/past2014artallen.html (figure 8 plan). A fresh LOC web fetch failed, so this pass used the previously acquired source image rather than claiming a newly examined high-resolution original.

Blender MCP aligned the front piazza-level row's header bottom and sill-wall top with the existing glazing bounds, z=9.125 and z=7.175 in Blender coordinates. Eight wall vertices changed; assertions verify all other wall vertices are unchanged. This removes 0.175 m of upper overlap and 0.055 m of lower overlap in the authored model. These are model measurements, not historical measurements. Window dimensions and pane divisions remain inferred. Reproducible pass: scripts/refine_window_clearance.py after refine_shutters.py.

No extra meshes, triangles or textures; hotel GLB stays 4,886,044 bytes. Prior capitals, shafts, shutter detail and embedded real CC0 timber imagery are retained. Texture registration and source rights are unchanged; no new photographic material match is claimed.

Next priorities: obtain higher-resolution sash evidence before changing pane divisions; assess the same overlap on the remaining window rows; continue the primary NYPL menu and Van Zandt interior-image research.

### Local verification

Build and whitespace checks passed. All eight destinations, dialogs and tree toggle passed at desktop 1440 x 1000 and emulated phone 390 x 844 with no page errors, failed local assets or horizontal overflow. Reviewed corrected shutter views on both sizes. Physical-device performance remains unmeasured. Before/after screenshots and export report retained in evidence/nightly-2026-12-15/.

### Published verification

Commit 5d0f006 pushed. Netlify production deploy 6b21e2dc4edfb2c828068d68 is ready. Published hotel GLB is byte-identical to the tested export. All eight live destinations passed desktop and emulated-phone browser checks, with no page errors, failed site assets or horizontal overflow. Live evidence retained under evidence/nightly-2026-12-15/live/.

## December 16, 2026 — clear the remaining window rows

Initial Git status was clean. Opened all eight live destinations on desktop and emulated phone, reviewed exterior piazza and dining-room views against the existing LOC east-facade photograph and published ground-floor plan. Sources: https://www.loc.gov/pictures/item/2016810546/ and https://www.pioneeramerica.org/past2014/past2014artallen.html (figure 8). Existing source files were reviewed; no new archival photograph acquired tonight.

Blender MCP corrected the remaining five front/rear wall rows whose header and sill bands overlapped their glazing. Forty vertices moved to existing glass bounds; assertions confirm all other wall vertices unchanged. Rows centered at z=4.05, 8.15 and 12.25 use glazing bounds center +/-0.975 m. The previously corrected front middle row is preserved. These are authored model measurements, not historical dimensions. Reproducible pass: scripts/refine_remaining_windows.py after refine_window_clearance.py.

No additional geometry or textures; hotel GLB remains 4,886,044 bytes. Real CC0 timber image textures, registration, rights and historical uncertainty remain unchanged. Dining furnishings and exact sash divisions remain inferred. Next priorities: higher-resolution sash evidence, primary NYPL menu record and original Van Zandt interior imagery.

### Local verification

Build and whitespace checks passed. All eight destinations, dialogs and tree toggle passed desktop 1440 x 1000 and emulated phone 390 x 844 with no page errors, failed local assets or horizontal overflow. Visually reviewed the corrected dining windows on desktop, the phone dining framing and the exterior piazza. Physical-device performance remains unmeasured. Before/after views and Blender assertions retained in evidence/nightly-2026-12-16/.

### Published verification

Commit 7783028 pushed. Netlify production deploy 6b2356928f29b254d03a321a is ready. Published hotel GLB is byte-identical to the tested export. All eight live destinations passed desktop and emulated-phone browser checks with no page errors, failed site assets or horizontal overflow. Live evidence retained under evidence/nightly-2026-12-16/live/.

## December 17, 2026 — dining window inspection viewpoint

Initial Git status clean. Read source, provenance, verification and previous log; opened all eight existing live views on desktop and phone, inspected piazza shutters and dining room against the existing LOC east-facade photograph and published figure 8 floor plan (https://www.loc.gov/pictures/item/2016810546/ and https://www.pioneeramerica.org/past2014/past2014artallen.html). The phone dining view faces along the room and cannot show the windows closely. Added a dedicated interior window destination, accessible beside the chandelier control, centered on the east-side glazing with wider phone framing. Extended browser checks to the ninth destination.

Blender MCP confirmed the current source scene; no geometry or texture changes were needed for this navigation pass. Existing real CC0 timber textures and registration are preserved. No newly verified interior photography or historical dimensions are claimed; the viewpoint labels sash divisions, trim, finishes and dimensions as inferred. No new asset downloads or rights assumptions.

Next priorities: improve the remaining simplified window trim only when supported by better evidence; locate the primary NYPL menu and original Van Zandt interior images.

### Local verification

Production build passed (existing bundle-size advisory). Nine destinations, archive/source dialogs and tree toggle passed at 1440 x 1000 desktop and 390 x 844 emulated phone, without page errors, failed site assets or horizontal overflow. Reviewed new desktop and phone window captures. The close-up makes the remaining simplified lateral reveals visible; refining those is a next priority. Before/after evidence retained under evidence/nightly-2026-12-17/. Physical devices not tested.

### Published verification

Commit 50fc968 pushed. Netlify production deploy 6b2486d24deebaea1a74c7a2 is ready. Published application bundle is byte-identical to the tested build. All nine live destinations passed desktop and emulated-phone browser checks with no page errors, failed site assets or horizontal overflow. Live evidence retained under evidence/nightly-2026-12-17/live/.

## December 18, 2026 — close ground-floor window side gaps

Initial Git status clean. Read source, provenance, verification and previous log. Opened all nine live destinations on desktop and phone; reviewed window and promenade close-ups against the existing LOC exterior and published floor plan: https://www.loc.gov/pictures/item/2016810546/ and https://www.pioneeramerica.org/past2014/past2014artallen.html (figure 8). The window view exposed open lateral strips showing the exterior shutters through the wall.

Blender MCP added 116 lateral infill blocks around 58 ground-floor front/rear windows as one mesh, using existing glazing and pier bounds. The infill is slightly recessed behind the trim to avoid coplanar faces. Assertions locate all 58 existing glazing boxes. Reproducible script: scripts/refine_ground_reveals.py, after refine_remaining_windows.py. Underlying window sizes, profiles and finishes remain inferred; no verified interior-photo match is claimed.

Added 1,392 triangles and 75,896 bytes; hotel GLB now 4,961,940 bytes. Existing real CC0 timber textures, rights and UV registration unchanged; no new image acquisition or texture replacement. Earlier architecture refinements retained. Next priorities: assess remaining upper-row reveal gaps, obtain higher-resolution sash evidence, locate primary NYPL menu and Van Zandt interior photographs.

### Local verification

Build and whitespace checks passed. Nine destinations, dialogs and tree toggle passed at desktop 1440 x 1000 and emulated phone 390 x 844 with no page errors, failed local assets or horizontal overflow. Reviewed corrected window screenshots on both sizes: lateral strips now show recessed wall infill instead of exterior shutters. GLB contains the new single mesh and both existing timber texture maps. Before/after images and export report retained under evidence/nightly-2026-12-18/. Physical-device performance unmeasured.

### Published verification

Commit c65ae65 pushed. Netlify production deploy 6b25d836d8a074ad58b5c34c is ready. Published hotel GLB is byte-identical to the tested export. All nine live destinations passed desktop and emulated-phone browser checks with no page errors, failed site assets or horizontal overflow. Live evidence retained under evidence/nightly-2026-12-18/live/.

## December 19, 2026 — upper-floor window side gaps

Initial Git status clean. Read source, provenance, verification and prior log. Opened all nine existing live destinations on desktop and phone; reviewed capital and dining-window close-ups and compared the existing LOC east-facade photograph with the published floor plan: https://www.loc.gov/pictures/item/2016810546/ and https://www.pioneeramerica.org/past2014/past2014artallen.html (figure 8). Added an upper-facade fly-in and captured the unchanged model there before repair: open strips beside glass exposed the opposite wall and floor.

Blender MCP filled lateral gaps at 101 upper-floor windows with 202 recessed blocks combined into one mesh; 15 previously detailed front piazza windows are excluded. Assertions locate all affected existing glass boxes. Script: scripts/refine_upper_reveals.py after refine_ground_reveals.py. Bounds are authored model dimensions, not historical measurements. The new Upper windows control includes wider phone framing and explicit inference labels. Exterior sash details on these simplified windows remain unfinished.

Added 2,424 triangles and 131,620 bytes; hotel GLB is 5,093,560 bytes. Ground-floor and earlier refinements retained. Existing real CC0 timber textures and registration unchanged; no new archival imagery acquired or interior-photo match claimed. Next priorities: photo-supported exterior sash detail outside the piazza, primary NYPL menu and original Van Zandt interior sources.

### Local verification

Build and whitespace checks passed. All ten destinations, dialogs and tree toggle passed desktop 1440 x 1000 and emulated phone 390 x 844 with no page errors, failed local assets or horizontal overflow. Reviewed upper-window before/after screenshots on desktop and the corrected phone view; lateral through-wall gaps are closed. Export retains ground-floor and upper infill meshes and both timber maps. Evidence saved under evidence/nightly-2026-12-19/. Physical-device performance unmeasured.

### Published verification

Commit 69d0930 pushed. Netlify production deploy 6b272a6229385d9179dd0a85 is ready. Published hotel GLB is byte-identical to the tested export. All ten live destinations passed desktop and emulated-phone browser checks with no page errors, failed site assets or horizontal overflow. Live evidence retained under evidence/nightly-2026-12-19/live/.

## December 20, 2026 — exterior sash across the east facade

Initial Git status clean. Read source, provenance, verification and previous log. Opened all ten live destinations at desktop and phone sizes; inspected upper-facade and dining views against the existing LOC facade photograph and published plan: https://www.loc.gov/pictures/item/2016810546/ and https://www.pioneeramerica.org/past2014/past2014artallen.html (figure 8). Exterior window framing is visible in the photograph, but the model outside the piazza showed uninterrupted glass because the original bars sit behind it.

Blender MCP added exterior sash bars to 72 east-facade windows, excluding the 15 already detailed piazza openings. Retained the existing inferred four-pane arrangement and dimensions; no claim that this pane count or profile was measured from the source. Original interior bars are retained. Script: scripts/refine_east_sash.py after refine_upper_reveals.py. Assertions locate all 72 glazing boxes.

One added mesh, 432 bars, 5,184 triangles; hotel GLB is 5,374,224 bytes (280,664-byte increase). Earlier architecture and both real CC0 timber maps retained. No texture replacement, changed registration or new archival image acquisition. Next priorities: verify rear-facade sash evidence before extending the treatment, improve remaining simplified shutters, locate primary NYPL menu and Van Zandt interior sources.

### Local verification

Build and whitespace checks passed. All ten destinations, dialogs and tree toggle passed desktop 1440 x 1000 and emulated phone 390 x 844 without page errors, failed local assets or horizontal overflow. Reviewed exterior upper-window framing on desktop and phone and the dining-room regression view. Before/after screenshots and export report retained in evidence/nightly-2026-12-20/. Physical-device performance remains unmeasured.

### Published verification

Commit 7c64f7c pushed. Netlify production deploy 6b287bad88dba36b7a824f97 is ready. Published hotel GLB is byte-identical to the tested export. All ten live destinations passed desktop and emulated-phone browser checks without page errors, failed site assets or horizontal overflow. Live evidence retained under evidence/nightly-2026-12-20/live/.

## December 21, 2026 — upper east-facade shutter relief

Initial Git status clean. Read source, provenance, verification and previous log. Opened all ten live destinations on desktop and phone; inspected upper-facade and dining-window views against existing LOC facade, 1897 piazza photograph and published floor plan. Sources: https://www.loc.gov/pictures/item/2016810546/ and https://www.pioneeramerica.org/past2014/past2014artallen.html (figures 8–9). Upper shutters were flat panels despite the louvered form visible in the archival evidence.

Blender MCP added framed relief to 58 existing upper east-facade shutter panels: two stiles, three rails and twenty angled louvers each. Connected-component inspection asserts exactly 58 target panels. The treatment extends the earlier piazza interpretation; slat count, profile, dimensions and green color are not measured historical facts. Script: scripts/refine_upper_shutters.py after refine_east_sash.py. Existing panels and all earlier detail remain.

One added mesh, 1,160 louvers, 17,400 triangles; hotel GLB is 6,314,548 bytes (940,324-byte increase). Existing real CC0 timber texture maps, rights and UV registration remain unchanged. No new photographic texture or verified interior image acquired. Next priorities: consider geometry sharing/compression before extending dense louvers further; verify rear sash evidence; pursue original interior images and the primary NYPL menu record.

### Local verification

Build and whitespace checks passed. All ten destinations, dialogs and tree toggle passed at desktop 1440 x 1000 and emulated phone 390 x 844 without page errors, failed local assets or horizontal overflow. Reviewed upper-shutter desktop and phone close-ups. Added geometry uses one mesh/draw call; the final trees-on report is 52 draw calls and 1,594,744 triangles including terrain and forest. Before/after screenshots and export report retained under evidence/nightly-2026-12-21/. Physical-device performance unmeasured.

### Published verification

Commit d5a945a pushed. Netlify production deploy 6b29cc950d448804e3391ccd is ready. Published hotel GLB is byte-identical to the tested export. All ten live destinations passed desktop and emulated-phone browser checks without page errors, failed site assets or horizontal overflow. Live evidence retained under evidence/nightly-2026-12-21/live/.

## December 22, 2026 — reduce facade shadow artifacts

Initial Git status clean. Read source, provenance, verification and previous log. Opened all ten live destinations on desktop and phone; reviewed upper-facade and dining views against the existing LOC photograph and published floor plan (https://www.loc.gov/pictures/item/2016810546/ and https://www.pioneeramerica.org/past2014/past2014artallen.html). Diagonal rendering bands crossed wall, sash, glass and shutters independently of the photographed architecture.

Changed directional-light depth bias from -0.0002 to -0.001, retaining normal bias 0.1, 2048-square shadow map and existing light position. Preliminary close-ups show substantially reduced banding, with column shadows on the promenade retained and no obvious new dining-room light leak. Lighting remains illustrative, not a measured historical sun position. This is a renderer correction; no Blender model mutation was needed.

Geometry, model bytes, textures and UV registration unchanged. Existing real CC0 timber imagery retained; no new source images acquired. Before views and targeted shadow comparisons retained in evidence/nightly-2026-12-22/ and evidence/shadow-*.png. Next priorities: geometry compression before more dense louvers, rear-facade evidence, original interior imagery and primary NYPL menu record.

### Local verification

Build and whitespace checks passed. All ten destinations, dialogs and tree toggle passed desktop 1440 x 1000 and emulated phone 390 x 844 with no page errors, failed local assets or horizontal overflow. Reviewed corrected desktop facade, promenade, dining room and phone upper-facade view. Rendering still uses 52 draw calls and 1,594,744 triangles with trees. Before/after evidence retained under evidence/nightly-2026-12-22/. Physical-device performance unmeasured.

### Published verification

Commit ae5c5cf pushed. Netlify production deploy 6b2b1d3fe9078474d07af3c2 is ready. Published application bundle is byte-identical to the tested build. All ten live destinations passed desktop and emulated-phone browser checks without page errors, failed site assets or horizontal overflow. Live evidence retained under evidence/nightly-2026-12-22/live/.

## December 23, 2026 — unobstructed close-up inspection

Initial Git status clean. Read source, provenance, verification and previous log. Opened all ten live destinations at desktop and phone sizes; reviewed phone upper-facade and interior window screenshots alongside the existing LOC facade image and published plan (https://www.loc.gov/pictures/item/2016810546/ and https://www.pioneeramerica.org/past2014/past2014artallen.html). Large labels and gradients obscured parts of the architecture during close inspection.

Added a Clear view toggle that hides the header, large text panels, map and navigation and removes screen gradients without changing the current camera destination. A small reconstruction-status label remains, including interpretive-interior wording. Show controls restores the interface; H toggles and Escape restores it. Keyboard shortcuts ignore open dialogs, editable fields and modifier keys. Existing orbit controls remain available. Extended browser checks verify panel hiding, gradient removal, retained status label, unchanged destination and restoration by button, H and Escape.

This is an inspection-interface improvement; no Blender model changes were needed. Geometry, real CC0 timber textures, UV registration and rights are unchanged. No new historical evidence or image acquisition is claimed. Next priorities: geometry compression before adding more dense louvers, verified rear-facade references and original interior imagery.

### Local verification

Production build passed. All ten destinations, dialogs and tree toggle passed desktop 1440 x 1000 and emulated phone 390 x 844 without page errors, failed local assets or horizontal overflow. Clear view passed additional assertions at promenade, upper facade and interior window destinations, including keyboard/button restoration and unchanged destination. Reviewed desktop promenade and phone upper-facade clear screenshots. Evidence retained under evidence/nightly-2026-12-23/. Physical devices not tested.

### Published verification

Commit 26e3302 pushed. Netlify production deploy 6b2c6fcc124704383f985224 is ready. Published application bundle is byte-identical to the tested build. All ten live destinations and clear-view hide/restore checks passed desktop and emulated phone without page errors, failed site assets or horizontal overflow. Live evidence retained under evidence/nightly-2026-12-23/live/.

## December 29, 2026 — East lawn photo comparison

Started with a clean tree. Reviewed the promenade, upper windows and dining window against the existing facade image and figure 8 plan. From The piazza, choose East lawn and Compare historic photo. The camera looks from the southeast along the dining wing toward the stairs. The desktop and narrower phone compositions are visual approximations. Closing the photo preserves the view. Clear view removes the surrounding labels.

The existing archive-east.jpg comes from https://www.loc.gov/pictures/item/2016810546/ (Detroit Publishing Co., no known restrictions on publication). The plan at https://www.pioneeramerica.org/past2014/past2014artallen.html remains research-only. No images were registered as textures. Blender MCP was unavailable. This camera and comparison update leaves geometry and material registration intact. Next examine the missing flagpole and angular terrain pad against the photograph and plan.

Production build and Chrome preview checks covered eleven destinations at 1440 × 1000 and emulated 390 × 844, including image decoding, dialog dismissal and Clear view. Baseline and preview captures are under evidence/nightly-2026-12-29/. Physical phones untested.

Published commit 3c4e248 to GitHub. Netlify deploy 6b353dca5c0b38e7ca324c4b reported ready. All eleven production destinations and photo comparison controls passed on desktop and emulated phone without page errors, failed site assets or overflow. Live captures saved alongside the baseline.

## December 30, 2026 — paired East lawn views

Started clean. Reviewed the live lawn, promenade, upper and dining window views alongside the east photograph and the floor plan in figure 8 of https://www.pioneeramerica.org/past2014/past2014artallen.html (research only). Compare historic photo now renders a second view from the loaded scene each time the panel opens. Both images remain visible together, stacked on narrow screens. A dedicated 43° camera at (34, 5, 79) looks toward (12, 6, 17) in viewer coordinates with the photograph's aspect ratio. Framing is approximate. The visitor's orbit stays independent.

The existing Detroit Publishing Co. photograph (https://www.loc.gov/pictures/item/2016810546/, no known restrictions on publication) remains separate from the model materials. Blender MCP was disconnected. Existing geometry and texture registration remain unchanged. Next address the missing flagpole and exposed rock along the abrupt lawn edge using Blender.

The production build passed all eleven preview destinations on desktop and emulated phone, including the new nonblank render and comparison width checks. Visually reviewed both layouts. Evidence saved under evidence/nightly-2026-12-30/.

Published commit 91e63c4. Netlify deploy 6b35a8bd14158a864325c8b4 ready. All eleven live destinations passed on desktop and emulated phone with comparison rendering and dismissal verified. No page errors, missing site assets or horizontal overflow.

## 2026-12-31 — East lawn flagpole

Compared exterior and interior camera stops with the archive and plan. The [Detroit Publishing photograph](https://www.loc.gov/pictures/item/2016810546/) shows a foreground pole. [Allen, figure 8](https://www.pioneeramerica.org/past2014/past2014artallen.html) marks it toward the lounge end. Used the plan for approximate placement (17 m east, 32 m north), since the photo and virtual camera do not align precisely. Height, taper, base, cap and paint are estimates. Retained existing texture sources.

Ran scripts/refine_flagpole.py via Blender MCP, anchored the mesh to terrain and exported the hotel. Added The piazza → Flagpole and clarified the East lawn comparison. Build and 12 desktop and mobile stops passed locally, including Clear view. Both ends are visible on the phone in Clear view. Captures in evidence/nightly-2026-12-31/{before,after}. Next compare more angles to constrain pole height and position and refine exposed ledge rock around the foundation.

Published 8683730 to Netlify deployment 6b36fc7c12bd9409096c25fb. Live GLB matched the local export byte for byte. All 12 stops passed on desktop and phone with no browser errors or layout overflow. Production captures saved under evidence/nightly-2026-12-31/live.

## 2027-01-01 — Grass along the east front

Inspected the piazza, flagpole, east comparison, dining room and window against the [east photograph](https://www.loc.gov/pictures/item/2016810546/) and [Allen figure 8](https://www.pioneeramerica.org/past2014/past2014artallen.html). The photograph shows turf between the hotel and exposed rock. The plan helps locate the frontage but does not specify a grass boundary.

Added a separate 960,180-byte Blender MCP lawn mesh with [Charlotte Baglioni’s Grass Ground](https://polyhaven.com/a/grass_ground) ([CC0](https://polyhaven.com/license)). The 2.51 m repeat, feathering and inferred tint are documented in provenance. Retained the original terrain and satellite layer. One extra draw call and 2,992 triangles. Run scripts/refine_lawn.py after refine_flagpole.py on a pre-lawn file.

Build and 12 preview stops passed on desktop and emulated phone. Reviewed the transitions at the steps and flagpole. Captures under evidence/nightly-2027-01-01/{before,after}. Next address the stretched satellite pixels on the steep ledge, especially in the East lawn foreground.
Published 95aa57b in Netlify deploy 6b384ddde553f0a9183c2277. Live lawn matched the export byte for byte. All 12 live stops passed on desktop and emulated phone with 1,602 lawn vertices, no browser errors and no overflow. Screenshots saved in evidence/nightly-2027-01-01/live.
