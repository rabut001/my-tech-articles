// プレビュー用の Qiita CLI が Qiita に送る通信を制限する。
// - 投稿と更新を止める(画面の「記事を投稿する」ボタンを押しても投稿されない)
// - 過去記事を取り込まない
const original = globalThis.fetch;

const json = (status, body) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json" },
  });

globalThis.fetch = async (input, init = {}) => {
  const { pathname } = new URL(typeof input === "string" ? input : (input.url ?? input));
  const method = (init.method ?? input.method ?? "GET").toUpperCase();

  if (pathname === "/api/v2/authenticated_user/items") return json(200, []);
  if (pathname === "/api/v2/authenticated_user/slides") {
    return json(403, { type: "beta_feature_required" });
  }
  // 書き込みの通信は、本文を表示用に変換する API だけを通す
  if (method !== "GET" && pathname !== "/api/preview") {
    console.error("プレビューからは投稿できません。scripts/publish.py を使ってください。");
    return json(403, { message: "Publishing is disabled in preview" });
  }
  return original(input, init);
};
