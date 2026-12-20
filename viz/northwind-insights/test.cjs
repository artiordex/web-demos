// 파일명 test.cjs | 경로 viz/northwind-insights/test.cjs | 목적 배포 화면과 SQL 표본 검증 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
const { chromium } = require("playwright-core");
const assert = require("node:assert/strict");
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME });
  try {
    const p = await b.newPage({ acceptDownloads: true });
    const faults = [];
    p.on("pageerror", (e) => faults.push(String(e)));
    p.on("response", (r) => {
      if (r.status() >= 400) faults.push(r.status() + " " + r.url());
    });
    p.setDefaultTimeout(20000);
    await p.goto(process.env.BASE || "http://127.0.0.1:8847/");
    await p.locator('a[href="./northwind-insights/"]').click();
    const wait = () => p.waitForSelector("#content:not([aria-busy]) article");
    const visit = async (id) => {
      await p.locator('nav a[href="#' + id + '"]').click();
      await p.waitForSelector('nav a[aria-current][href="#' + id + '"]');
      await wait();
    };
    const orders = p.locator(".metric b").nth(1);
    await wait();
    assert.equal(await orders.textContent(), "16,818");
    assert.equal(
      await p.locator(".metric b").first().textContent(),
      "$458,746,702",
    );
    assert.equal(await p.locator("[data-view=area] tbody tr").count(), 44);
    assert.equal(await p.locator("[data-view=line] tbody td").count(), 44 * 9);
    assert.equal(await p.locator("canvas").count(), 7);
    assert.equal(await p.locator(".map circle").count(), 70);
    assert.equal(await p.locator(".tree rect").count(), 9);
    await p.waitForSelector("[data-view=heat] .heatmaplayer image");
    await p.waitForSelector("[data-view=timeline] .scatterlayer .trace");
    for (const id of [
      "area",
      "bars",
      "line",
      "scatter",
      "pies",
      "radar",
      "stack",
      "timeline",
      "heat",
      "map",
      "org",
      "stats",
    ]) {
      await visit(id);
      assert(
        (await p.locator("[data-view=" + id + "] tbody tr").count()) > 0,
        id,
      );
      if (id === "bars")
        for (const [i, n] of [
          [1, 3],
          [2, 9],
          [3, 12],
        ]) {
          await p.locator(".actions button").nth(i).click();
          assert.equal(await p.locator("tbody tr").count(), n);
        }
      if (id === "pies")
        await p.locator("article select").selectOption("2018-02");
      if (id === "timeline") {
        await p.locator(".actions button").nth(1).click();
        assert((await p.locator("tbody tr").count()) > 175);
      }
      if (id === "heat") assert.equal(await p.locator(".plot").count(), 3);
      if (id === "map") {
        await p.locator("article select").selectOption({ index: 2 });
        assert.match(await p.innerText(".note"), /건/);
      }
      if (id === "stats") assert.equal(await p.locator("table").count(), 7);
    }
    await visit("home");
    await p.selectOption("#year", "2019");
    await wait();
    assert.equal(await orders.textContent(), "4,977");
    await p.selectOption("#category", { label: "Produce" });
    await wait();
    assert.notEqual(await orders.textContent(), "4,977");
    assert.equal(await p.locator("[data-view=area] tbody tr").count(), 12);
    await p.click("#reset");
    await wait();
    assert.equal(await orders.textContent(), "16,818");
    await p.click("#theme");
    assert(await p.locator("html.dark").count());
    await p.setViewportSize({ width: 360, height: 740 });
    await p.waitForSelector(".heatmaplayer image");
    await p.waitForFunction(() =>
      [
        ...document.querySelectorAll("canvas,.js-plotly-plot .svg-container"),
      ].every((n) => n.clientWidth <= n.closest("article").clientWidth),
    );
    await p.waitForFunction(
      () => document.documentElement.scrollWidth <= innerWidth,
    );
    await visit("sql");
    await p.fill(
      "textarea",
      "SELECT COUNT(DISTINCT OrderId),SUM(NetCents),SUM(Quantity) FROM OrderDetail",
    );
    await p.click(".primary");
    await p.waitForSelector("#result td", { timeout: 45000 });
    assert.deepEqual(await p.locator("#result td").allTextContents(), [
      "16818",
      "45874670227",
      "15855513",
    ]);
    const file = p.waitForEvent("download");
    await p.getByText("결과 CSV").click();
    assert.equal((await file).suggestedFilename(), "northwind.csv");
    await p.fill("textarea", "DELETE FROM Orders");
    await p.click(".primary");
    await p.waitForSelector("#result .error");
    await p.locator("article select").first().selectOption("Employee");
    await p.waitForSelector("#result td");
    assert.equal(await p.locator("#result tbody tr").count(), 9);
    assert.deepEqual(faults, []);
    console.log("PASS", p.url(), "charts, filters, mobile, SQLite, CSV");
  } finally {
    await b.close();
  }
})();
