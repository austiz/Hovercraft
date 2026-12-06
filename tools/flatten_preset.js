// Flatten a Bambu Studio preset (system or user) into one standalone JSON file.
//
// Bambu Studio's command line loads a preset file as flat keys and ignores
// its "inherits" / "include" chain, so a system preset passed straight in
// gives you the parent's defaults (0.2 mm layers, 2 walls...) with only the
// leaf's few keys applied.  This resolves the chain and merges overrides.
//
//   node flatten_preset.js <kind> <preset name> <out.json> [from] [overrides.json]
//
// kind: machine | process | filament.  from: "system" for machine and
// filament (the slicer refuses a user-defined machine), "User" for process.
// overrides.json is a file (PowerShell mangles inline JSON quotes).
//
// Where presets are looked up, first hit wins: the system profiles Studio
// caches in %APPDATA% (gone until Studio next starts after an update), the
// ones shipped with the install (brand folders included, e.g. SUNLU\), then
// your own presets in every %APPDATA%\BambuStudio\user\<account>\ folder
// (a saved flow calibration inherits a system preset and resolves through it).
const fs = require("fs"), path = require("path");
const STUDIO = path.join(process.env.APPDATA, "BambuStudio");
const USER = path.join(STUDIO, "user");
const ROOTS = [
  path.join(STUDIO, "system", "BBL"),
  path.join(process.env.ProgramFiles || "C:\\Program Files", "Bambu Studio", "resources", "profiles", "BBL"),
  ...(fs.existsSync(USER) ? fs.readdirSync(USER).map(a => path.join(USER, a)) : []),
];

function find(kind, name) {
  for (const r of ROOTS) {
    const dir = path.join(r, kind);
    const f = path.join(dir, name + ".json");
    if (fs.existsSync(f)) return f;
    // third-party brands sit one folder down: filament\SUNLU\SUNLU PLA+ 2.0 @BBL X1C.json
    if (!fs.existsSync(dir)) continue;
    for (const d of fs.readdirSync(dir, { withFileTypes: true })) {
      const g = path.join(dir, d.name, name + ".json");
      if (d.isDirectory() && fs.existsSync(g)) return g;
    }
  }
  throw new Error(`${kind} preset "${name}" not found in:\n  ` + ROOTS.join("\n  "));
}

function load(kind, name) {
  const j = JSON.parse(fs.readFileSync(find(kind, name), "utf8"));
  let base = {};
  if (j.inherits) base = load(kind, j.inherits);
  if (Array.isArray(j.include)) for (const inc of j.include) Object.assign(base, load(kind, inc));
  const out = Object.assign({}, base, j);
  delete out.inherits; delete out.include;
  return out;
}

const [,, kind, name, outFile, from = "system", overridesFile] = process.argv;
const flat = load(kind, name);
if (overridesFile) Object.assign(flat, JSON.parse(fs.readFileSync(overridesFile, "utf8")));
flat.from = from;
fs.writeFileSync(outFile, JSON.stringify(flat, null, 1));
console.log(`${path.basename(outFile)}: ${flat.name}` +
  (flat.layer_height ? `  layer ${flat.layer_height}  walls ${flat.wall_loops}  infill ${flat.sparse_infill_density}  support ${flat.enable_support}  brim ${flat.brim_type}` : ""));
