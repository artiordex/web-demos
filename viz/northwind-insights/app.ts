// 파일명 app.ts | 경로 viz/northwind-insights/app.ts | 목적 필터와 차트 렌더링 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
type Row = [string, string, string, number, number, number];
const get = (selector: string) =>
  document.querySelector<HTMLElement>(selector)!;
const year = get("#year") as HTMLSelectElement;
const category = get("#category") as HTMLSelectElement;
const number = (value: number) => Math.round(value).toLocaleString("en-US");
const usd = (value: number) => "$" + number(value);
function group(rows: Row[], index: 0 | 1) {
  const sums = new Map<string, number>();
  for (const r of rows) sums.set(r[index], (sums.get(r[index]) ?? 0) + r[3]);
  return [...sums];
}
function start(rows: Row[]) {
  year.add(new Option("전체 연도", ""));
  for (const y of new Set(rows.map((r) => r[0].slice(0, 4))))
    year.add(new Option(y, y));
  category.add(new Option("전체 분류", "All"));
  for (const c of new Set(rows.map((r) => r[2])))
    if (c !== "All") category.add(new Option(c, c));
  function draw() {
    const selected = rows.filter(
      (r) => r[0].startsWith(year.value) && r[2] === category.value,
    );
    const months = group(selected, 0);
    const countries = group(selected, 1).sort((a, b) => b[1] - a[1]);
    const total = (i: 3 | 4 | 5) => selected.reduce((s, r) => s + r[i], 0);
    const first = months[0][0],
      last = months.at(-1)![0];
    get("#status").textContent =
      first + " — " + last + "  ·  " + countries.length + "개국";
    get("section").innerHTML =
      "<aside>매출<strong>" +
      usd(total(3)) +
      "</strong></aside><aside>주문 수<strong>" +
      number(total(5)) +
      "</strong></aside><aside>판매 수량<strong>" +
      number(total(4)) +
      "</strong></aside>";
    const peak = Math.max(...months.map((m) => m[1]));
    const bars = get("#bars");
    bars.replaceChildren();
    for (const [month, value] of months) {
      const bar = document.createElement("i");
      bar.tabIndex = 0;
      bar.style.height = (value / peak) * 100 + "%";
      bar.title = month + "  ·  " + usd(value);
      bar.setAttribute("aria-label", bar.title);
      const show = () => {
        get("#detail").textContent = bar.title;
      };
      bar.onfocus = bar.onpointerenter = bar.onclick = show;
      if (value === peak) show();
      bars.append(bar);
    }
    get("footer").innerHTML = "<div>" + first + "</div>" + last;
    const list = get("#countries");
    list.replaceChildren();
    for (const [country, value] of countries.slice(0, 5)) {
      const amount = document.createElement("span");
      amount.textContent = usd(value);
      const meter = document.createElement("progress");
      meter.max = countries[0][1];
      meter.value = value;
      list.append(amount, country, meter);
    }
  }
  year.onchange = category.onchange = draw;
  get("button").onclick = () => {
    year.selectedIndex = category.selectedIndex = 0;
    draw();
  };
  draw();
}
fetch("./data.json")
  .then((r) => {
    if (!r.ok) throw Error();
    return r.json();
  })
  .then(start)
  .catch(() => {
    get("#status").textContent =
      "데이터를 불러오지 못했습니다. 새로고침해 주세요";
  });
