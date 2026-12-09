---
name: "site-constraints-map"
description: "Build a site constraints map and table for a bid or site appraisal from OS Data Hub base mapping plus Planning Data constraint layers (conservation areas, listed buildings, flood risk zones, tree preservation orders, article 4, green belt and more), output in site-logistics-plan's formats. Use when a bid or plan needs 'site constraints', 'what's near the site?' or a constraints plan."
---

# Site constraints map

Your own map skill, instead of an unvetted community OS MCP.

## Before you start
- **Licensing:** check OS Data Hub terms for the product and plan you use (OS OpenData vs Premium, and whether the use is commercial), and the attribution wording. These were not researched; confirm them before the first bid use. Planning Data (planning.data.gov.uk) layers carry their own licences (often OGL); record each one.
- Keep API keys in the environment or a secrets store, never in a skill file, config committed to git, or the map output.
- Plan the run with cunning-plan (number of layers, API calls, output format).

## Workflow
1. **Site.** Get the boundary: a red-line file (GeoJSON/KML/shapefile), coordinates, or a postcode/UPRN plus a drawn boundary. Confirm it with the user; never guess a boundary.
2. **Base map.** OS Data Hub (Maps API or vector tiles) at a suitable scale with attribution.
3. **Constraint layers** from Planning Data (the Buyer Intel Feeds connector can fetch Planning Data URLs): conservation areas, listed buildings (and their outlines where available), flood risk zones, tree preservation orders and zones, article 4 directions, green belt, scheduled monuments, SSSIs and other designations, brownfield land, and local plan allocations where published. Query by the site boundary plus a buffer (default 250 m; say which).
4. **Table:** for each constraint: type, name/reference, on site / within buffer (distance), source dataset and date, and the implication for the bid or logistics plan (e.g. "TPO trees on frontage: protect root zones during deliveries").
5. **Map:** site boundary, buffer, constraint layers with a legend, north arrow, scale bar, attribution and data date. Output PNG/PDF for the bid and GeoJSON for reuse, in site-logistics-plan's formats so its access routes and compounds can be laid over.
6. **Caveat** in the output: data as of the download date; not a substitute for a planning search or survey.

## Rules
- No constraint is "none" unless the layer was actually queried; say "not checked" otherwise.
- Never generate a photo-like image of the site.
