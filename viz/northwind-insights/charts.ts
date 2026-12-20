// 파일명 charts.ts | 경로 viz/northwind-insights/charts.ts | 목적 원본 차트와 상세 분석 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
import Chart from "chart.js/auto";
import type { ChartConfiguration, ChartType, ChartDataset } from "chart.js";
import {
  el,
  css,
  usd,
  num,
  rank,
  table,
  actions,
  type Groups,
  type Dict,
  type Report,
  type Meta,
} from "./model";
type Plot = {
  newPlot: (
    e: HTMLElement,
    data: unknown[],
    layout: object,
    options: object,
  ) => Promise<unknown>;
  purge: (e: HTMLElement) => void;
};
declare global {
  interface Window {
    Plotly: Plot;
  }
}
let plotting: Promise<Plot> | undefined;
function loadPlot() {
  return (plotting ??= new Promise((resolve, reject) => {
    const script = el("script", document.head);
    script.src = "./plotly.js";
    script.onload = () => resolve(window.Plotly);
    script.onerror = () => {
      plotting = undefined;
      reject(Error());
    };
  }));
}
const seasons = ["봄", "여름", "가을", "겨울"];
const season = (date: string) =>
  Math.floor(((Number(date.slice(5, 7)) + 9) % 12) / 3);
const short = (v: number) =>
  Intl.NumberFormat("en-US", {
    notation: "compact",
    maximumFractionDigits: 1,
  }).format(v);
const head = (g: Dict<number>) => Object.keys(g).sort((a, b) => g[b] - g[a]);
const colors = [
  "#139e86",
  "#5384dc",
  "#eb9055",
  "#9173cc",
  "#c2a53d",
  "#d56080",
  "#39afc4",
  "#7aab58",
];
const accent = () =>
  document.documentElement.classList.contains("dark") ? "#59dab2" : "#098572";
export function visuals(
  m: Meta,
  r: Report,
  detail: boolean,
  clean: (f: () => void) => void,
) {
  const categories = m.categories.filter((c) => r.categories[c]);
  const months = Object.keys(r.months);
  const products = rank(r.products, 1);
  const name = (pid: string) => m.products[pid][0];
  const customer = (id: string) => m.buyers[id][0] || id;
  const stock = (c: string) =>
    Object.values(m.products).reduce(
      (v, [, category, n]) => v + (category === c ? n : 0),
      0,
    );
  const seasonal = seasons.map((_, i) =>
    categories.map(
      (c) =>
        months.reduce(
          (v, k) => v + (season(k) === i ? r.monthly[k][c]?.[0] || 0 : 0),
          0,
        ) / 100,
    ),
  );
  function canvas(
    p: HTMLElement,
    type: ChartType,
    labels: string[],
    datasets: ChartDataset[],
    opts: {
      axis?: string;
      horizontal?: boolean;
      stacked?: boolean;
      legend?: boolean;
      scatter?: boolean;
    } = {},
  ) {
    const area = el("div", p, "chart");
    const surface = el("canvas", area);
    surface.setAttribute("role", "img");
    surface.setAttribute(
      "aria-label",
      p.closest("article")!.querySelector("h2")!.textContent || "차트",
    );
    const radial = type === "radar",
      pie = type === "pie";
    const ticks = { color: css("sub"), font: { size: 11 }, maxRotation: 25 };
    const value = {
      beginAtZero: true,
      stacked: opts.stacked,
      grid: { color: css("line") },
      ticks: { ...ticks, callback: (v: number | string) => short(Number(v)) },
      title: { display: !!opts.axis, text: opts.axis, color: css("sub") },
    };
    const key = {
      stacked: opts.stacked,
      grid: { display: false },
      ticks: { ...ticks, maxTicksLimit: opts.horizontal ? 14 : 10 },
    };
    const config: ChartConfiguration = {
      type,
      data: { labels, datasets },
      options: {
        animation: false,
        responsive: true,
        maintainAspectRatio: false,
        color: css("sub"),
        indexAxis: opts.horizontal ? "y" : "x",
        interaction: {
          mode: type === "line" ? "index" : "nearest",
          intersect: false,
        },
        plugins: {
          legend: {
            display: opts.legend ?? datasets.length > 1,
            position: "bottom",
            labels: {
              color: css("sub"),
              usePointStyle: true,
              boxWidth: 8,
              boxHeight: 7,
              font: { size: 11 },
            },
          },
          tooltip: {
            callbacks: {
              label: (t) => {
                const v = t.raw;
                if (typeof v === "object" && v !== null && "x" in v && "y" in v)
                  return (
                    labels[t.dataIndex] +
                    " · 재고 " +
                    v.x +
                    " · 판매 " +
                    num(Number(v.y))
                  );
                return (
                  (t.dataset.label || t.label) +
                  " · " +
                  (opts.axis === "USD" || pie ? "$" : "") +
                  num(Number(v))
                );
              },
            },
          },
        },
        scales: pie
          ? {}
          : radial
            ? {
                r: {
                  beginAtZero: true,
                  grid: { color: css("line") },
                  angleLines: { color: css("line") },
                  pointLabels: { color: css("sub") },
                  ticks: { display: false },
                },
              }
            : opts.scatter
              ? {
                  x: {
                    ...value,
                    title: {
                      display: true,
                      text: "재고 수량",
                      color: css("sub"),
                    },
                  },
                  y: { ...value, beginAtZero: false, grace: "8%" },
                }
              : {
                  x: opts.horizontal ? value : key,
                  y: opts.horizontal ? key : value,
                },
      },
    };
    const chart = new Chart(surface, config);
    clean(() => chart.destroy());
    return () => chart.destroy();
  }
  function plot(p: HTMLElement, data: unknown[], layout: object) {
    const target = el("div", p, "plot", "차트 불러오는 중…");
    let disposed = false;
    const cleanup = () => {
      if (disposed) return;
      disposed = true;
      if (window.Plotly) window.Plotly.purge(target);
    };
    clean(cleanup);
    loadPlot()
      .then(async (lib) => {
        if (disposed || !target.isConnected) return;
        target.textContent = "";
        await lib.newPlot(
          target,
          data,
          {
            margin: { l: 97, r: 15, b: 58, t: 12 },
            font: { family: "system-ui", size: 11, color: css("sub") },
            paper_bgcolor: "transparent",
            plot_bgcolor: "transparent",
            ...layout,
          },
          { responsive: true, displaylogo: false, displayModeBar: false },
        );
      })
      .catch(() => {
        target.textContent =
          "차트를 표시할 수 없습니다. 데이터 표를 확인하세요";
      });
    return cleanup;
  }
  function series(p: HTMLElement, kind: "area" | "line") {
    const area = kind === "area";
    const dates = months;
    const datasets = (area ? ["매출"] : categories).map((c, i) => {
      const color = area ? accent() : colors[m.categories.indexOf(c)];
      return {
        label: c,
        data: dates.map(
          (k) => (area ? r.months[k][0] : r.monthly[k][c]?.[0] || 0) / 100,
        ),
        borderColor: color,
        backgroundColor: color + "30",
        fill: area,
        borderWidth: area ? 2.4 : 1.9,
        pointRadius: dates.length > 20 ? 1 : 2.5,
        tension: 0.16,
      };
    });
    canvas(p, "line", dates, datasets, { axis: "USD" });
    table(
      p,
      ["월", ...datasets.map((d) => d.label)],
      dates.map((k, i) => [k, ...datasets.map((d) => usd(d.data[i] * 100))]),
      true,
    );
  }
  function bars(p: HTMLElement) {
    const cities = rank(r.cities).slice(0, 12);
    const groups = [
      r.staff,
      r.shippers,
      r.regions,
      Object.fromEntries(cities.map((k) => [k, r.cities[k][0] / 100])),
    ];
    const target = el("div", p);
    let destroy: (() => void) | undefined;
    const init = actions(p, ["직원", "배송사", "권역", "도시 매출"], (i) => {
      destroy?.();
      target.replaceChildren();
      const dict = groups[i],
        keys = head(dict);
      const labels = keys.map((k) =>
        i === 0 ? "직원 " + k : i === 1 ? m.carriers[k][0] : k.split(",")[0],
      );
      const data = keys.map((k) => dict[k]),
        unit = i === 3 ? "USD" : "주문 수";
      destroy = canvas(
        target,
        "bar",
        labels,
        [
          {
            data,
            label: unit,
            backgroundColor: colors,
            borderRadius: 4,
            maxBarThickness: 40,
          },
        ],
        { axis: unit, horizontal: i >= 2 },
      );
      table(
        target,
        ["구분", unit],
        keys.map((k, j) => [i === 3 ? k : labels[j], dict[k]]),
        true,
      );
    });
    p.append(target);
    init();
  }
  function pies(p: HTMLElement) {
    const select = el("select", p) as HTMLSelectElement;
    select.setAttribute("aria-label", "구성비 조회 월");
    select.add(new Option("선택 기간 전체", ""));
    months.forEach((k) => select.add(new Option(k, k)));
    const target = el("div", p);
    let destroy: (() => void) | undefined;
    const draw = () => {
      destroy?.();
      target.replaceChildren();
      const g = select.value ? r.monthly[select.value] : r.categories;
      const values = categories.map((k) => (g[k]?.[0] || 0) / 100);
      destroy = canvas(
        target,
        "pie",
        categories,
        [
          {
            data: values,
            backgroundColor: categories.map(
              (c) => colors[m.categories.indexOf(c)],
            ),
            borderColor: css("panel"),
            borderWidth: 2,
          },
        ],
        { legend: true },
      );
      const total = values.reduce((a, b) => a + b, 0);
      table(
        target,
        ["분류", "매출", "비중"],
        categories.map((k, i) => [
          k,
          usd(values[i] * 100),
          num((values[i] / total) * 100) + "%",
        ]),
        true,
      );
    };
    select.onchange = draw;
    draw();
  }
  function stack(p: HTMLElement) {
    const ids = rank(r.customers).slice(0, 10);
    const labels = ids.map(customer);
    canvas(
      p,
      "bar",
      ids,
      categories.map((c) => ({
        label: c,
        data: ids.map((id) => (r.by_customer[id][c] || 0) / 100),
        backgroundColor: colors[m.categories.indexOf(c)],
      })),
      { stacked: true, axis: "USD" },
    );
    table(
      p,
      ["고객 ID", "고객사", "매출"],
      ids.map((k, i) => [k, labels[i], usd(r.customers[k][0])]),
      true,
    );
    if (detail) {
      el("h3", p, "", "상품별 판매 수량 상위 10개");
      const ids = products.slice(0, 10);
      canvas(
        p,
        "bar",
        ids.map(name),
        [
          {
            label: "판매 수량",
            data: ids.map((k) => r.products[k][1]),
            backgroundColor: accent(),
          },
        ],
        { horizontal: true },
      );
    }
  }
  function radar(p: HTMLElement) {
    const single = categories.length === 1;
    const labels = single ? seasons : categories;
    const groups = single ? [seasonal.map((x) => x[0])] : seasonal;
    canvas(
      p,
      "radar",
      labels,
      groups.map((data, i) => ({
        label: single ? categories[0] : seasons[i],
        data,
        backgroundColor: colors[i] + "26",
        borderColor: colors[i],
        borderWidth: 1.8,
        pointRadius: 2,
      })),
      { axis: "USD" },
    );
    table(
      p,
      ["분류", ...seasons],
      categories.map((c, i) => [c, ...seasonal.map((s) => usd(s[i] * 100))]),
      true,
    );
  }
  function scatter(p: HTMLElement) {
    canvas(
      p,
      "scatter",
      products.map(name),
      [
        {
          data: products.map((k) => ({
            x: m.products[k][2],
            y: r.products[k][1],
          })),
          backgroundColor: products.map(
            (k) => colors[m.categories.indexOf(m.products[k][1])] + "cd",
          ),
          pointRadius: 5,
        },
      ],
      { scatter: true, axis: "판매 수량" },
    );
    table(
      p,
      ["상품", "재고", "판매 수량", "매출"],
      products.map((k) => [
        name(k),
        m.products[k][2],
        r.products[k][1],
        usd(r.products[k][0]),
      ]),
      true,
    );
    if (detail) {
      el("h3", p, "", "분류별 상품 매출");
      canvas(
        p,
        "bar",
        categories,
        [
          {
            label: "매출",
            data: categories.map((c) => r.categories[c][0] / 100),
            backgroundColor: colors,
          },
        ],
        { axis: "USD" },
      );
    }
  }
  function timeline(p: HTMLElement) {
    let previous: (() => void) | undefined;
    const target = el("div", p);
    const init = actions(
      p,
      ["월별 주문", "주별 주문", "계절별 주문", "월별 수량"],
      (i) => {
        previous?.();
        target.replaceChildren();
        const weeks = i === 1;
        const source = weeks ? r.weekly : r.monthly;
        const labels = i === 2 ? seasons : Object.keys(source);
        const series = categories.map((c) =>
          labels.map((k, j) =>
            i === 2
              ? months.reduce(
                  (v, d) => v + (season(d) === j ? source[d][c]?.[2] || 0 : 0),
                  0,
                )
              : source[k][c]?.[i === 3 ? 1 : 2] || 0,
          ),
        );
        previous = plot(
          target,
          categories.map((c, j) => ({
            type: "scatter",
            name: c,
            mode: "lines+markers",
            x: labels,
            y: series[j],
            marker: {
              color: colors[m.categories.indexOf(c)],
              size: weeks ? 3 : 5,
            },
          })),
          {
            margin: { l: 55, r: 15, t: 10, b: 55 },
            showlegend: detail,
            legend: { orientation: "h", y: -0.25 },
            xaxis: { type: "category", nticks: 7 },
            yaxis: { rangemode: "tozero", gridcolor: css("line") },
            hovermode: "x unified",
          },
        );
        table(
          target,
          ["기간", ...categories],
          labels.map((k, j) => [k, ...series.map((s) => s[j])]),
          true,
        );
      },
    );
    p.append(target);
    init();
  }
  function heat(p: HTMLElement) {
    const labels = ["매출 USD", "재고", "판매 수량", "주문 수"];
    const data = categories.map((c) => [
      r.categories[c][0] / 100,
      stock(c),
      r.categories[c][1],
      r.categories[c][2],
    ]);
    const palette = [
      [0, "#eff6e6"],
      [0.5, "#64c4aa"],
      [1, "#00635a"],
    ];
    plot(
      p,
      [
        {
          type: "heatmap",
          x: labels,
          y: categories,
          z: data.map((row) =>
            row.map((v, i) => v / Math.max(1, ...data.map((d) => d[i]))),
          ),
          customdata: data,
          hovertemplate: "%{y} · %{x} %{customdata:,.2f}<extra></extra>",
          xgap: 3,
          ygap: 3,
          showscale: false,
          colorscale: palette,
          zmin: 0,
          zmax: 1,
        },
      ],
      { yaxis: { autorange: "reversed" } },
    );
    table(
      p,
      ["분류", ...labels],
      categories.map((c, i) => [c, ...data[i]]),
      true,
    );
    if (detail) {
      el("h3", p, "", "계절별 상품 분류 매출");
      plot(
        p,
        [
          {
            type: "heatmap",
            x: seasons,
            y: categories,
            z: categories.map((_, i) => seasonal.map((s) => s[i])),
            colorscale: palette,
            showscale: false,
            hovertemplate: "%{x} · %{y} $%{z:,.2f}<extra></extra>",
          },
        ],
        { yaxis: { autorange: "reversed" } },
      );
      el("h3", p, "", "주차별 상품 분류 매출");
      const weeks = Object.keys(r.weekly);
      const z = categories.map((c) =>
        weeks.map((w) => (r.weekly[w][c]?.[0] || 0) / 100),
      );
      plot(
        p,
        [
          {
            type: "heatmap",
            x: weeks,
            y: categories,
            z,
            colorscale: palette,
            showscale: false,
            hovertemplate: "%{x} · %{y} $%{z:,.2f}<extra></extra>",
          },
        ],
        { xaxis: { nticks: 8, type: "category" } },
      );
      table(
        p,
        ["ISO 주차", ...categories],
        weeks.map((w, i) => [w, ...z.map((v) => usd(v[i] * 100))]),
        true,
      );
    }
  }
  return {
    area: (p: HTMLElement) => series(p, "area"),
    line: (p: HTMLElement) => series(p, "line"),
    bars,
    scatter,
    pies,
    radar,
    stack,
    timeline,
    heat,
  };
}
