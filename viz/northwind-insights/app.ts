// 파일명 app.ts | 경로 viz/northwind-insights/app.ts | 목적 대시보드 탐색과 필터 및 주문 통계 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
import {
  el,
  rank,
  sum,
  table,
  num,
  usd,
  money,
  type Report,
  type Meta,
  type Groups,
} from "./model";
import { visuals } from "./charts";
import { world, org } from "./geo";
import { lab } from "./lab";

const get = (selector: string) =>
  document.querySelector<HTMLElement>(selector)!;
const year = get("#year") as HTMLSelectElement,
  category = get("#category") as HTMLSelectElement;
const content = get("#content"),
  status = get("#status");
const pages = {
  home: [
    "대시보드",
    "M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z",
    "",
  ],
  area: ["월별 매출", "M3 20V9l6 4 6-9 6 5v11z", "주문일 기준 · 할인 후 매출"],
  bars: [
    "주문 비교",
    "M4 20V9h3v11z M11 20V4h3v16z M18 20V13h3v7z",
    "직원·배송사·권역별 주문 및 상위 12개 도시 매출",
  ],
  line: [
    "분류별 추이",
    "M2 17l6-8 5 4 8-10M2 21h20",
    "상품 분류별 월 매출 · USD",
  ],
  scatter: [
    "재고와 판매량",
    "M4 20h17 M4 20V3 M9 10h1v1H9z M16 5h1v1h-1z M12 15h1v1h-1z M19 12h1v1h-1z",
    "상품별 재고 스냅샷과 기간 내 판매 수량",
  ],
  pies: [
    "매출 구성비",
    "M10 3a9 9 0 1 0 11 11H10z M14 3v7h7a8 8 0 0 0-7-7z",
    "상품 분류별 비중 · 월 선택 가능",
  ],
  radar: [
    "계절별 매출",
    "M12 2l10 7-4 12H6L2 9z M12 2v11L2 9 M12 13l10-4 M12 13l6 8 M12 13l-6 8",
    "3·6·9·12월부터 각각 봄·여름·가을·겨울",
  ],
  stack: [
    "고객별 매출",
    "M3 4h18v4H3z M3 10h14v4H3z M3 16h10v4H3z",
    "매출 상위 10개 고객의 분류별 구성",
  ],
  timeline: [
    "주문 타임라인",
    "M3 12h4l3-9 4 18 3-9h4",
    "분류별 고유 주문 · 분류 간 중복 가능 · ISO 주차",
  ],
  heat: [
    "매출·재고 히트맵",
    "M3 3h18v18H3z M3 9h18M3 15h18M9 3v18M15 3v18",
    "열마다 최댓값에 가까울수록 진한 색",
  ],
  map: [
    "배송 지도",
    "M2 6l7-3 6 3 7-3v15l-7 3-6-3-7 3z M9 3v15 M15 6v15",
    "배송 도시를 선택해 주문 수와 매출 확인",
  ],
  org: [
    "직원 조직도",
    "M9 3h6v5H9zM12 8v4H5v4 M12 12h7v4 M2 16h6v5H2z M16 16h6v5h-6z",
    "직원 ID와 직책 · 선택 기간 내 담당 주문 수",
  ],
  stats: [
    "주문 통계",
    "M3 4h18v16H3z M3 10h18 M3 15h18 M10 4v16",
    "15개 지표 · 선택한 기간과 상품 분류 적용",
  ],
  sql: [
    "SQL 실습",
    "M5 5c0-4 14-4 14 0s-14 4-14 0v14c0 4 14 4 14 0V5 M5 12c0 4 14 4 14 0",
    "테이블 탐색과 CSV 내보내기",
  ],
} as const;
type Page = keyof typeof pages;
const ids = Object.keys(pages) as Page[];
let meta: Meta,
  seq = 0,
  dispose: (() => void)[] = [],
  mode = false;
const cache = new Map<string, Report>();
function page(): Page {
  return ids.find((id) => location.hash === "#" + id) || "home";
}
function addCard(grid: HTMLElement, id: Page, home: boolean) {
  const card = el("article", grid);
  card.dataset.view = id;
  const bar = el("div", card, "cardhead"),
    heading = el("div", bar);
  el("h2", heading, "", pages[id][0]);
  el("p", heading, "", pages[id][2]);
  if (home) {
    const a = el("a", bar, "", "상세 보기 ↗");
    a.href = "#" + id;
    a.setAttribute("aria-label", pages[id][0] + " 상세 보기");
  }
  return card;
}
function metrics(r: Report) {
  const m = el("section", content, "kpis");
  const total = sum(r.months),
    count = sum(r.months, 2);
  for (const [label, value, hint] of [
    ["매출", money(total), "USD · 할인 적용"],
    ["주문 수", num(count), "고유 주문 기준"],
    [
      "판매 수량",
      num(sum(r.months, 1)),
      Object.keys(r.products).length + "개 상품",
    ],
    [
      "평균 주문액",
      usd(total / count),
      Object.keys(r.customers).length + "개 고객사",
    ],
  ]) {
    const card = el("div", m, "metric");
    el("span", card, "", label);
    el("b", card, "", value);
    el("em", card, "", hint);
  }
}
function geography(r: Report) {
  const countries: Groups = {};
  for (const [k, values] of Object.entries(r.cities)) {
    const name = k.split(", ").at(-1)!;
    const bucket = (countries[name] ??= [0, 0, 0]);
    values.forEach((v, i) => (bucket[i] += v));
  }
  return countries;
}
function statistics(p: HTMLElement, r: Report, home: boolean) {
  const n = sum(r.months, 2);
  const buyer = (i: number) => {
    const k = rank(r.customers, i)[0];
    return (
      (meta.buyers[k][0] || k) +
      " · " +
      (i === 0 ? usd(r.customers[k][0]) : num(r.customers[k][2]) + "건")
    );
  };
  const rows = [
    ["총 주문 수", n],
    ["평균 주문액", usd(sum(r.months) / n)],
    ["최고 주문액", usd(r.maximum)],
    ["최저 주문액", usd(r.minimum)],
    ["매출 1위 고객", buyer(0)],
    ["주문 수 1위 고객", buyer(2)],
    ["전체 직원 수", Object.keys(meta.staff).length],
    ["지연 출고", r.late],
    ["출고일 미기록", r.pending],
  ];
  table(p, ["주문 지표", "값"], rows);
  if (home) return;
  el(
    "p",
    p,
    "note",
    "지연 출고는 출고일이 요청일보다 늦은 주문입니다. 출고일이 비어 있는 경우 배송 상태를 추정하지 않습니다.",
  );
  for (const [title, groups, i] of [
    ["판매 수량 상위 상품", r.products, 1],
    ["매출 상위 분류", r.categories, 0],
    ["매출 상위 상품", r.products, 0],
  ] as const) {
    el("h3", p, "", title);
    table(
      p,
      ["이름", i ? "수량" : "매출"],
      rank(groups, i)
        .slice(0, 5)
        .map((k) => [
          groups === r.products ? meta.products[k][0] : k,
          i ? groups[k][1] : usd(groups[k][0]),
        ]),
    );
  }
  const annual: Groups = {};
  for (const [k, v] of Object.entries(r.months)) {
    const row = (annual[k.slice(0, 4)] ??= [0, 0, 0]);
    v.forEach((n, j) => (row[j] += n));
  }
  for (const [title, g] of [
    ["배송 국가", geography(r)],
    ["연도", annual],
    ["주문 월", r.months],
  ] as const) {
    table(
      p,
      [title, "주문 수", "판매 수량", "매출"],
      (title === "배송 국가" ? rank(g) : Object.keys(g)).map((k) => [
        k,
        g[k][2],
        g[k][1],
        usd(g[k][0]),
      ]),
    );
  }
}
function draw(r: Report, id: Page) {
  dispose.forEach((fn) => fn());
  dispose = [];
  content.replaceChildren();
  const home = id === "home";
  if (!home) el("a", content, "back", "← 대시보드 전체 보기").href = "#home";
  if (id !== "sql") metrics(r);
  const grid = el("div", content, home ? "grid" : "grid detail");
  const views = visuals(meta, r, !home, (fn) => dispose.push(fn));
  const drawOne = (key: Page) => {
    const card = addCard(grid, key, home);
    if (key === "map") {
      card.classList.add("full");
      world(card, meta, r);
    } else if (key === "org") {
      card.classList.add("full");
      org(card, meta, r);
    } else if (key === "stats") {
      card.classList.add("full");
      statistics(card, r, home);
    } else if (key === "sql") {
      dispose.push(lab(card, meta));
    } else if (key !== "home") views[key](card);
  };
  if (home) {
    for (const key of ids.slice(1, -1)) {
      drawOne(key);
      if (key === "heat") {
        const card = el("article", grid);
        el("h2", card, "", "배송 국가별 매출 상위 5개국");
        const countries = geography(r);
        table(
          card,
          ["국가", "주문 수", "매출"],
          rank(countries)
            .slice(0, 5)
            .map((k) => [k, countries[k][2], usd(countries[k][0])]),
        );
        el("a", card, "back", "국가 전체 보기 ↗").href = "#stats";
      }
    }
  } else drawOne(id);
}
async function load<T>(file: string): Promise<T> {
  const response = await fetch("./reports/" + file + ".json");
  if (!response.ok) throw Error(file);
  return response.json();
}
async function refresh() {
  const current = ++seq,
    id = page(),
    key = year.value + "-" + category.value;
  const title = id === "home" ? "매출 대시보드" : pages[id][0];
  document.title = title + " · Northwind Insights";
  get("h1").textContent = title;
  for (const link of document.querySelectorAll("nav a")) {
    if (link.getAttribute("href") === "#" + id)
      link.setAttribute("aria-current", "page");
    else link.removeAttribute("aria-current");
  }
  for (const n of [year, category, get("#reset")]) n.hidden = id === "sql";
  status.textContent = "불러오는 중…";
  content.setAttribute("aria-busy", "true");
  try {
    const report = cache.get(key) ?? (await load<Report>(key));
    if (current !== seq) return;
    cache.set(key, report);
    const dates = Object.keys(report.months);
    draw(report, id);
    status.textContent =
      id === "sql"
        ? "2018–2021 · SQLite"
        : dates[0] +
          " — " +
          dates.at(-1) +
          " · " +
          Object.keys(geography(report)).length +
          "개국 · " +
          Object.keys(report.cities).length +
          "개 도시";
  } catch (error) {
    if (current !== seq) return;
    console.error(error);
    status.textContent = "데이터를 표시하지 못했습니다";
    content.replaceChildren();
    el("button", content, "", "다시 시도").onclick = () => location.reload();
  } finally {
    if (current === seq) content.removeAttribute("aria-busy");
  }
}
function theme() {
  document.documentElement.classList.toggle("dark", mode);
  get("#theme").textContent = mode ? "라이트 모드" : "다크 모드";
  get("#theme").setAttribute("aria-pressed", String(mode));
}
async function main() {
  try {
    mode = localStorage.getItem("northwind-theme") === "dark";
  } catch {}
  theme();
  const nav = get("nav");
  for (const id of ids) {
    if (id === "area" || id === "map")
      el("span", nav, "", id === "area" ? "시각화" : "데이터 탐색");
    const link = el("a", nav);
    link.href = "#" + id;
    link.innerHTML =
      '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" aria-hidden="true"><path d="' +
      pages[id][1] +
      '"/></svg>';
    link.append(pages[id][0]);
  }
  meta = await load<Meta>("meta");
  for (let y = 2018; y <= 2021; y++) year.add(new Option(y + "년", String(y)));
  meta.categories.forEach((name, i) =>
    category.add(new Option(name, String(i + 1))),
  );
  year.onchange = category.onchange = refresh;
  get("#reset").onclick = () => {
    year.selectedIndex = category.selectedIndex = 0;
    refresh();
  };
  get("#theme").onclick = () => {
    mode = !mode;
    theme();
    try {
      localStorage.setItem("northwind-theme", mode ? "dark" : "light");
    } catch {}
    if (page() !== "sql") refresh();
  };
  window.onhashchange = () => {
    scrollTo(0, 0);
    refresh();
  };
  await refresh();
}
main().catch(() => {
  status.textContent = "데이터 목록을 불러오지 못했습니다. 새로고침해 주세요";
});
