# Delivery and verification — December 9, 2026

- Live: https://catskill-mountain-house-twin.netlify.app
- Repository: https://github.com/pdxor/catskill-mountain-house
- Netlify production deploy: `6b196cd7739abb231bf53e02`, confirmed `ready`.
- Publication used the Netlify CLI after the GitHub push; automatic Git-based builds have not been configured.
- Production build passed with Vite 7.3.8. The Three.js bundle produces a size advisory; no build errors.
- npm audit: zero vulnerabilities after updating the inherited Vite version.
- Published-site Chrome checks passed at 1440 × 1000 and emulated phone 390 × 844: all four viewpoints, archive dialog, source dialog, tree toggle on desktop, no page errors or missing local assets, no horizontal overflow.
- Models loaded: 66,049 terrain vertices, 14,672 illustrative tree placements.
- Blender MCP generated the hotel and terrain, exported GLBs, added the forest to the editable source and packed source imagery.
- Visual checks corrected face normals, lighting, mobile framing, text contrast and trees over the two lake surfaces.

Screenshots and machine-readable test results are stored locally in `evidence/` (excluded from Git). Phone checks use browser emulation; physical-device performance was not measured. Historical fidelity is limited by available evidence; the interior is explicitly interpretive. See `public/assets/provenance.json`.
