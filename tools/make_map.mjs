// One-off: draw the land for the coauthor map and record the projection, so build.py can place
// each coauthor's city on it. Run from a folder where world-atlas@2, d3-geo@3 and topojson-client@3
// are installed:
//   node tools/make_map.mjs /path/to/node_modules > data/map.json
// Map data: Natural Earth via world-atlas (public domain), 1:110m scale.
// The frame runs from the eastern Americas across the Atlantic and Europe to Iran (Reza asked for Iran
// to be visible, December 2026). If a coauthor joins from elsewhere, widen BOX and run this again.
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import path from "node:path";

const modules = process.argv[2];
const require = createRequire(path.join(modules, "noop.js"));
const { geoEqualEarth, geoPath } = require("d3-geo");
const { feature } = require("topojson-client");
const topo = JSON.parse(readFileSync(path.join(modules, "world-atlas/land-110m.json"), "utf8"));
const land = feature(topo, topo.objects.land);

const W = 960, H = 400, ROTATE = 14;
const BOX = { type: "MultiPoint", coordinates: [[-92, 22], [-92, 50], [-35, 58], [10, 60], [66, 40], [66, 24], [20, 24], [-35, 18]] };
const projection = geoEqualEarth().rotate([ROTATE, 0]).fitExtent([[24, 24], [W - 24, H - 24]], BOX).clipExtent([[0, 0], [W, H]]);
const pathGen = geoPath(projection).digits(1);

// The land is clipped to the frame (clipExtent above), so the file stays small.
const d = pathGen(land);
process.stdout.write(JSON.stringify({
  width: W, height: H,
  projection: { type: "equalEarth", rotate: ROTATE, scale: projection.scale(), translate: projection.translate() },
  // a check point so build.py can confirm it projects the same way: Paris
  check: { lonlat: [2.35, 48.86], xy: projection([2.35, 48.86]) },
  land: d,
}));
