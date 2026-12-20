// 파일명 build.mjs | 경로 viz/northwind-insights/build.mjs | 목적 브라우저 번들과 라이선스 생성 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
import { build } from "esbuild";
import {
  readFileSync as read,
  copyFileSync as copy,
  writeFileSync as write,
  existsSync,
} from "node:fs";
const src = "viz/northwind-insights/",
  out = "docs/northwind-insights/";
const result = await build({
  entryPoints: [src + "app.ts", src + "query.ts"],
  outdir: out,
  format: "esm",
  bundle: true,
  minify: true,
  metafile: true,
  target: "es2022",
  legalComments: "inline",
});
copy(
  "node_modules/sql.js/dist/sql-wasm-browser.wasm",
  out + "sql-wasm-browser.wasm",
);
copy(
  "node_modules/plotly.js-cartesian-dist-min/plotly-cartesian.min.js",
  out + "plotly.js",
);
for (const f of ["index.html", "style.css", "LICENSE"])
  copy(src + f, out + (f === "LICENSE" ? "LICENSE.txt" : f));
const packages = new Set(["plotly.js-cartesian-dist-min", "world-atlas"]);
for (const path of Object.keys(result.metafile.inputs)) {
  const name = path.match(/^node_modules\/((?:@[^/]+\/)?[^/]+)/)?.[1];
  if (name) packages.add(name);
}
let text =
  "Northwind sample · MIT (LICENSE.txt)\nMap data · Natural Earth via world-atlas · City coordinates © OpenStreetMap contributors https://www.openstreetmap.org/copyright\n";
for (const name of [...packages].sort()) {
  const root = "node_modules/" + name + "/";
  const file = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENSE.MIT"].find(
    (f) => existsSync(root + f),
  );
  if (!file) throw Error(name);
  text +=
    "\n" +
    name +
    " " +
    JSON.parse(read(root + "package.json")).version +
    "\n" +
    read(root + file, "utf8") +
    "\n";
}
write(out + "credits.txt", text);
