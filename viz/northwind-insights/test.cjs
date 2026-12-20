// 파일명 test.cjs | 경로 viz/northwind-insights/test.cjs | 목적 브라우저 필터 검증 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
const { chromium } = require("playwright-core");
const assert = require("node:assert/strict");
(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME });
  try {
    const page = await browser.newPage();
    await page.goto(process.env.BASE || "http://localhost:8080/");
    await page.locator('a[href="./northwind-insights/"]').click();
    await page.waitForSelector("#bars i", {timeout: 6000});
    const orders = page.locator("strong").nth(1);
    assert.equal(await orders.innerText(), "16,818");
    await page.selectOption("#year", "2019");
    assert.equal(await orders.innerText(), "4,977");
    await page.selectOption("#category", "Produce");
    assert.equal(await page.locator("#bars i").count(), 12);
    assert.notEqual(await orders.innerText(), "4,977");
    await page.click("button");
    assert.equal(await orders.innerText(), "16,818");
    await page.setViewportSize({ width: 360, height: 800 });
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  } finally {
    await browser.close();
  }
})();
