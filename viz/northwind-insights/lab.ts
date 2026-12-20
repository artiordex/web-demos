// 파일명 lab.ts | 경로 viz/northwind-insights/lab.ts | 목적 SQL 실습과 데이터 탐색 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
import { el, table, type Meta } from "./model";
const samples = [
  [
    "월별 매출",
    "SELECT * FROM MonthlyCategorySales ORDER BY mon, CategoryName",
  ],
  [
    "연도별 주문과 매출",
    "SELECT substr(OrderDate,1,4) AS year, COUNT(DISTINCT Id) AS orders,\n       SUM(NetCents)/100.0 AS sales\nFROM Sales GROUP BY year",
  ],
  [
    "직원별 주문",
    "SELECT EmployeeId, COUNT(*) AS orders FROM Orders\nGROUP BY EmployeeId ORDER BY orders DESC",
  ],
  [
    "상품별 재고",
    "SELECT ProductName, UnitsInStock FROM Product ORDER BY UnitsInStock DESC",
  ],
  [
    "지연 출고",
    "SELECT ShipCountry, COUNT(*) AS late FROM Orders\nWHERE ShippedDate > RequiredDate GROUP BY ShipCountry ORDER BY late DESC",
  ],
];
export function lab(parent: HTMLElement, m: Meta) {
  el(
    "p",
    parent,
    "",
    "전체 기간 샘플 DB · 첫 실행 시 약 6.5MB 다운로드 · 로컬 SQLite 읽기 전용 · 최대 500행",
  );
  const row = el("div", parent, "row");
  const tables = el("select", row) as HTMLSelectElement;
  tables.setAttribute("aria-label", "테이블 선택");
  tables.add(new Option("테이블 탐색", ""));
  for (const name of Object.keys(m.tables)) tables.add(new Option(name, name));
  const examples = el("select", row) as HTMLSelectElement;
  examples.setAttribute("aria-label", "예제 쿼리");
  samples.forEach(([title], i) => examples.add(new Option(title, String(i))));
  const input = el("textarea", parent) as HTMLTextAreaElement;
  input.rows = 5;
  input.spellcheck = false;
  input.value = samples[0][1];
  input.setAttribute("aria-label", "SQL");
  const controls = el("div", parent, "actions");
  const run = el("button", controls, "primary", "실행");
  const cancel = el("button", controls, "", "중지");
  const csv = el("button", controls, "", "결과 CSV");
  const result = el("div", parent);
  result.id = "result";
  result.setAttribute("role", "status");
  let worker: Worker | undefined, timer: number;
  cancel.disabled = csv.disabled = true;
  function stop(reason = "") {
    clearTimeout(timer);
    worker?.terminate();
    worker = undefined;
    run.disabled = false;
    cancel.disabled = true;
    result.textContent = reason;
  }
  function execute() {
    if (run.disabled) return;
    const w = (worker ??= new Worker("./query.js", { type: "module" }));
    run.disabled = csv.disabled = true;
    cancel.disabled = false;
    result.textContent = "조회 중…";
    timer = window.setTimeout(() => stop("30초를 초과해 중지했습니다"), 30000);
    w.onerror = () => stop("실행기를 시작하지 못했습니다. 다시 시도하세요");
    w.onmessage = ({ data }) => {
      clearTimeout(timer);
      run.disabled = false;
      cancel.disabled = true;
      result.replaceChildren();
      if (data.error) {
        el("p", result, "error", data.error);
        return;
      }
      el(
        "p",
        result,
        "",
        data.more ? "처음 500행 표시" : data.rows.length + "행",
      );
      table(result, data.columns, data.rows);
      csv.disabled = false;
      csv.onclick = () => {
        const escape = (s: string) =>
          '"' +
          (/^[=+@\-\t\r]/.test(s) ? "'" : "") +
          s.replaceAll('"', '""') +
          '"';
        const content = [data.columns, ...data.rows]
          .map((r) => r.map(escape).join(","))
          .join("\r\n");
        const url = URL.createObjectURL(
          new Blob(["\ufeff" + content], { type: "text/csv;charset=utf-8" }),
        );
        const link = document.createElement("a");
        link.href = url;
        link.download = "northwind.csv";
        link.click();
        setTimeout(() => URL.revokeObjectURL(url), 1000);
      };
    };
    w.postMessage(input.value);
  }
  run.onclick = execute;
  cancel.onclick = () => stop("조회 취소됨");
  input.onkeydown = (e) => {
    if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) execute();
  };
  tables.onchange = () => {
    if (tables.value) {
      input.value = 'SELECT * FROM "' + tables.value + '"';
      execute();
    }
  };
  examples.onchange = () => {
    tables.value = "";
    input.value = samples[examples.selectedIndex][1];
    execute();
  };
  return () => stop();
}
