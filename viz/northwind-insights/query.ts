// 파일명 query.ts | 경로 viz/northwind-insights/query.ts | 목적 별도 스레드에서 공개 표본 조회 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
import init from "sql.js";
async function open() {
  const [sql, response] = await Promise.all([
    init({ locateFile: (file) => new URL(file, import.meta.url).href }),
    fetch("./northwind.sqlite.gz"),
  ]);
  if (!response.ok) throw Error("샘플 DB를 불러오지 못했습니다");
  const bytes = new Uint8Array(await response.arrayBuffer());
  const raw =
    bytes[0] === 31
      ? new Uint8Array(
          await new Response(
            new Blob([bytes])
              .stream()
              .pipeThrough(new DecompressionStream("gzip")),
          ).arrayBuffer(),
        )
      : bytes;
  const db = new sql.Database(raw);
  db.run("PRAGMA query_only=ON");
  return db;
}
const ready = open();
self.onmessage = async ({ data: input }: MessageEvent<string>) => {
  try {
    const db = await ready;
    const sql = input.trim().replace(/;$/, "");
    if (
      !/^(select|with)\b/i.test(sql) ||
      sql.includes(";") ||
      sql.length > 10000
    )
      throw Error("SELECT 또는 WITH 조회문 1개만 입력하세요");
    const stmt = db.prepare("SELECT * FROM (" + sql + "\n) LIMIT 501");
    try {
      const columns = stmt.getColumnNames(),
        rows: string[][] = [];
      while (stmt.step())
        rows.push(
          stmt
            .get()
            .map((v) => (v === null ? "NULL" : String(v).slice(0, 500))),
        );
      self.postMessage({
        columns,
        rows: rows.slice(0, 500),
        more: rows.length > 500,
      });
    } finally {
      stmt.free();
    }
  } catch (error) {
    self.postMessage({ error: String(error) });
  }
};
