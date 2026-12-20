// 파일명 geo.ts | 경로 viz/northwind-insights/geo.ts | 목적 배송 지도와 직원 계층 시각화 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
import {
  select,
  geoPath,
  geoNaturalEarth1,
  zoom,
  zoomIdentity,
  scaleSqrt,
  stratify,
  tree,
  linkHorizontal,
} from "d3";
import { feature } from "topojson-client";
import atlas from "world-atlas/countries-110m.json";
import type { Topology, GeometryCollection } from "topojson-specification";
import {
  el,
  num,
  usd,
  rank,
  table,
  css,
  type Meta,
  type Report,
} from "./model";
export function world(parent: HTMLElement, m: Meta, r: Report) {
  const sorted = rank(r.cities, 2);
  const btns = el("div", parent, "actions");
  const info = el("div", parent, "note");
  const svg = select(el("div", parent, "map"))
    .append("svg")
    .attr("viewBox", "0 0 920 442")
    .attr("aria-label", "도시별 주문 건수");
  const g = svg.append("g");
  const data = atlas as unknown as Topology<{ countries: GeometryCollection }>;
  const land = feature(data, data.objects.countries);
  const projection = geoNaturalEarth1().fitExtent(
    [
      [8, 6],
      [912, 434],
    ],
    land,
  );
  g.selectAll("path")
    .data(land.features)
    .join("path")
    .attr("d", geoPath(projection))
    .attr("fill", css("land"))
    .attr("stroke", css("sea"))
    .attr("stroke-width", 0.7);
  const scale = scaleSqrt().domain([0, r.cities[sorted[0]][2]]).range([1, 14]);
  const position = (k: string) => projection([m.cities[k][1], m.cities[k][0]])!;
  const label = (k: string) =>
    k + " · " + num(r.cities[k][2]) + "건 · " + usd(r.cities[k][0]);
  const show = (k: string) => {
    info.textContent = label(k);
  };
  const circles = g
    .selectAll("circle")
    .data(sorted)
    .join("circle")
    .attr("cx", (k) => position(k)[0])
    .attr("cy", (k) => position(k)[1])
    .attr("tabindex", 0)
    .attr("aria-label", label);
  const z = zoom<SVGSVGElement, unknown>()
    .scaleExtent([1, 16])
    .filter((e) => e.type !== "wheel" || e.ctrlKey)
    .on("zoom", (e) => {
      g.attr("transform", e.transform.toString());
      circles.attr(
        "r",
        (k) => scale(r.cities[k][2]) / Math.sqrt(e.transform.k),
      );
    });
  svg.call(z).call(z.transform, zoomIdentity);
  const menu = el("select", btns) as HTMLSelectElement;
  menu.setAttribute("aria-label", "배송 도시");
  sorted.forEach((k) => menu.add(new Option(k, k)));
  function center(k: string) {
    show(k);
    menu.value = k;
    const [x, y] = position(k);
    svg.call(
      z.transform,
      zoomIdentity.translate(460, 221).scale(6).translate(-x, -y),
    );
  }
  menu.onchange = () => center(menu.value);
  circles
    .on("pointerenter focus", (_, k) => show(k))
    .on("click", (_, k) => center(k))
    .on("keydown", (e, k) => {
      if (e.key === "Enter") center(k);
    });
  show(sorted[0]);
  for (const [s, factor] of [
    ["확대", 1.6],
    ["축소", 0.625],
    ["전체 지도", 0],
  ] as const)
    el("button", btns, "", s).onclick = () => {
      if (factor) svg.call(z.scaleBy, factor);
      else svg.call(z.transform, zoomIdentity);
    };
  el(
    "p",
    parent,
    "",
    "원 크기 = 주문 건수 · Natural Earth · © OpenStreetMap contributors",
  );
  table(
    parent,
    ["배송 도시", "주문 수", "매출"],
    sorted.map((k) => [k, r.cities[k][2], usd(r.cities[k][0])]),
    true,
  );
}
export function org(parent: HTMLElement, m: Meta, r: Report) {
  const ids = Object.keys(m.staff);
  const root = stratify<string>()
    .id((d) => d)
    .parentId((d) => m.staff[d][1]?.toString())(ids);
  const treeData = tree<string>().size([460, 620])(root);
  const svg = select(el("div", parent, "tree"))
    .append("svg")
    .attr("viewBox", "0 0 920 520")
    .attr("role", "img")
    .attr("aria-label", "직원별 상급자와 주문 건수");
  const g = svg.append("g").attr("transform", "translate(150,30)");
  const path = linkHorizontal();
  g.selectAll("path")
    .data(treeData.links())
    .join("path")
    .attr("d", (l) =>
      path({
        source: [l.source.y, l.source.x],
        target: [l.target.y, l.target.x],
      }),
    )
    .attr("fill", "none")
    .attr("stroke", css("sub"))
    .attr("stroke-width", 1.4);
  const cards = g
    .selectAll("g")
    .data(treeData.descendants())
    .join("g")
    .attr("transform", (d) => "translate(" + d.y + "," + d.x + ")");
  cards
    .append("rect")
    .attr("x", -120)
    .attr("y", -25)
    .attr("width", 240)
    .attr("height", 50)
    .attr("rx", 9)
    .attr("fill", css("soft"))
    .attr("stroke", css("line"));
  cards
    .append("text")
    .attr("text-anchor", "middle")
    .attr("y", -4)
    .text((d) => m.staff[d.data][0]);
  cards
    .append("text")
    .attr("text-anchor", "middle")
    .attr("class", "count")
    .attr("y", 15)
    .text((d) => "직원 " + d.id + " · " + num(r.staff[d.data] || 0) + "건");
  table(
    parent,
    ["직원", "직책", "상급자", "주문 수"],
    ids.map((k) => [k, m.staff[k][0], m.staff[k][1] ?? "—", r.staff[k] || 0]),
    true,
  );
}
