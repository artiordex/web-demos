// 파일명 model.ts | 경로 viz/northwind-insights/model.ts | 목적 차트 데이터 계약과 표 렌더링 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
export type Dict<T> = Record<string, T>;
export type M = [number, number, number];
export type Groups = Dict<M>;
export interface Meta {
  categories: string[];
  products: Dict<[string, string, number]>;
  staff: Dict<[string, number | null]>;
  cities: Dict<[number, number]>;
  carriers: Dict<[string]>;
  buyers: Dict<[string | null]>;
  tables: Dict<[]>;
}
export interface Report {
  months: Groups;
  cities: Groups;
  products: Groups;
  customers: Groups;
  categories: Groups;
  monthly: Dict<Groups>;
  weekly: Dict<Groups>;
  by_customer: Dict<Dict<number>>;
  staff: Dict<number>;
  shippers: Dict<number>;
  regions: Dict<number>;
  late: number;
  pending: number;
  minimum: number;
  maximum: number;
}
export const el = <K extends keyof HTMLElementTagNameMap>(
  tag: K,
  parent: HTMLElement,
  cls = "",
  text = "",
) => {
  const n = document.createElement(tag);
  n.className = cls;
  n.textContent = text;
  parent.append(n);
  return n;
};
export const num = (v: number) =>
  v.toLocaleString("en-US", { maximumFractionDigits: 2 });
export const money = (c: number) => "$" + num(Math.round(c / 100));
export const usd = (c: number) =>
  "$" +
  (c / 100).toLocaleString("en-US", {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });
export const css = (key: string) =>
  getComputedStyle(document.documentElement)
    .getPropertyValue("--" + key)
    .trim();
export const rank = (g: Groups, i = 0) =>
  Object.keys(g).sort((a, b) => g[b][i] - g[a][i]);
export const sum = (g: Groups, i = 0) =>
  Object.values(g).reduce((s, v) => s + v[i], 0);
export function table(
  parent: HTMLElement,
  headers: string[],
  rows: (string | number)[][],
  fold = false,
) {
  if (fold) {
    parent = el("details", parent);
    el("summary", parent, "", "데이터 표 보기");
  }
  const t = el("table", el("div", parent, "scroll"));
  const h = el("tr", el("thead", t));
  for (const name of headers) el("th", h, "", name);
  const b = el("tbody", t);
  for (const values of rows) {
    const row = el("tr", b);
    for (const value of values)
      el("td", row, "", typeof value === "number" ? num(value) : value);
  }
}
export function actions(
  parent: HTMLElement,
  labels: string[],
  run: (i: number) => void,
) {
  const bar = el("div", parent, "actions");
  const buttons = labels.map((s, i) => {
    const b = el("button", bar, "", s);
    b.onclick = () => {
      buttons.forEach((n, j) => {
        n.classList.toggle("active", i === j);
        n.setAttribute("aria-pressed", String(i === j));
      });
      run(i);
    };
    return b;
  });
  return () => buttons[0].click();
}
