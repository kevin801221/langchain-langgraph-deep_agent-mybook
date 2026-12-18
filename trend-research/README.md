# 這期選題的依據

這份紀錄回答兩個問題：課堂範例要從哪個版本開始？哪些舊教學需要改寫？範圍限於本書所用的 LangChain 生態與 MCP Python SDK。

## GitHub 查核快照

查詢時間 2026-12-18 17:05 UTC。提交區間 2026-11-18 至 2026-12-17，共 30 天。

| GitHub 專案 | 查詢時累計 Stars | 預設分支提交數 | 查詢時狀態 |
|---|---:|---:|---|
| [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | 150,949 | [196](https://api.github.com/repos/langchain-ai/langchain/commits?per_page=1&since=2026-11-18T00%3A00%3A00Z&until=2026-12-17T23%3A59%3A59Z) | 未封存 |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 46,491 | [115](https://api.github.com/repos/langchain-ai/langgraph/commits?per_page=1&since=2026-11-18T00%3A00%3A00Z&until=2026-12-17T23%3A59%3A59Z) | 未封存 |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 32,097 | [496](https://api.github.com/repos/langchain-ai/deepagents/commits?per_page=1&since=2026-11-18T00%3A00%3A00Z&until=2026-12-17T23%3A59%3A59Z) | 未封存 |
| [langchain-ai/open-swe](https://github.com/langchain-ai/open-swe) | 11,333 | [1,176](https://api.github.com/repos/langchain-ai/open-swe/commits?per_page=1&since=2026-11-18T00%3A00%3A00Z&until=2026-12-17T23%3A59%3A59Z) | 未封存 |
| [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) | 25,195 | [95](https://api.github.com/repos/modelcontextprotocol/python-sdk/commits?per_page=1&since=2026-11-18T00%3A00%3A00Z&until=2026-12-17T23%3A59%3A59Z) | 未封存 |
| [langchain-ai/langchain-mcp-adapters](https://github.com/langchain-ai/langchain-mcp-adapters) | 3,636 | [0](https://api.github.com/repos/langchain-ai/langchain-mcp-adapters/commits?per_page=1&since=2026-11-18T00%3A00%3A00Z&until=2026-12-17T23%3A59%3A59Z) | 封存 |
| [langchain-ai/open_deep_research](https://github.com/langchain-ai/open_deep_research) | 12,669 | [0](https://api.github.com/repos/langchain-ai/open_deep_research/commits?per_page=1&since=2026-11-18T00%3A00%3A00Z&until=2026-12-17T23%3A59%3A59Z) | 封存 |
| [langchain-ai/rag-from-scratch](https://github.com/langchain-ai/rag-from-scratch) | 10,322 | [0](https://api.github.com/repos/langchain-ai/rag-from-scratch/commits?per_page=1&since=2026-11-18T00%3A00%3A00Z&until=2026-12-17T23%3A59%3A59Z) | 封存 |

Stars 顯示歷來收藏量，無法從一次查詢得知這個月新增多少。提交數取自 GitHub Commits API 在預設分支指定日期區間的分頁總數，可能包含自動化提交和合併。不同專案的合併方式、團隊規模差異很大。數字可供判斷更新頻率，無法推算市場占有率、企業實際採用或教學品質。

這次未取得 LinkedIn、官方部落格及 GitHub 新增 Star 明細，因此沒有社群熱度分數。下方是依教材缺口選的專案，沒有按人氣排序。

## 讀完資料後做了哪些取捨

| 觀察與原始來源 | 教材決定 | 課堂可重現的證據 |
|---|---|---|
| [舊 MCP adapter 的遷移公告](https://github.com/langchain-ai/langchain-mcp-adapters#readme) 指向 [LangChain 內建 MCP](https://github.com/langchain-ai/langchain/tree/849d7189db394b0287395d54f295448929a2f0b3/libs/langchain_v1/examples/mcp) | [05 雙倉查貨](../notebooks/Lab05_mcp_inventory.ipynb) 改用 Beta API 與兩個記憶體內服務 | 比較有庫存、零庫存、逾時三種結果 |
| [LangGraph SQLite checkpointer](https://github.com/langchain-ai/langgraph/tree/452cf7cd7941c826eac700af27374650198dca13/libs/checkpoint-sqlite) 可跨連線恢復 | [06 物流派單](../notebooks/Lab06_durable_dispatch.ipynb) 拆開流程狀態與配送單 | 配送端提交後模擬斷線，恢復後只有一筆 |
| 早期 RAG 範例庫已封存，改參考 [現行 Retrieval 文件](https://github.com/langchain-ai/docs/blob/295c9eecb7672b424088a38a9425d22f2c9988e7/src/oss/langchain/retrieval.mdx) | [07 補助查詢](../notebooks/Lab07_policy_rag.ipynb) 與 [書稿助理](../projects/book_assistant/) 分開教「可以看」和「找得到」 | 核對權限、生效日、引用位置及無結果路徑 |
| Open Deep Research 累計破萬星但已封存，[Deep Agents 仍收錄研究範例](https://github.com/langchain-ai/deepagents/tree/c3a6f03ad18c8f71b146861b238bd0eb8c1fd33c/examples/deep_research) | [08 平行研究](../notebooks/Lab08_research_brief.ipynb) 將這份快照當作資料集 | 逆序、重複、缺資料、矛盾均有測試 |
| [Content Builder](https://github.com/langchain-ai/deepagents/tree/c3a6f03ad18c8f71b146861b238bd0eb8c1fd33c/examples/content-builder-agent) 結合技能、子代理與檔案 | [09 共同編輯](../notebooks/Lab09_editorial_skills.ipynb) 用術語表測試委派 | 替換 SKILL.md，觀察譯名回傳 |
| [Rubric Middleware](https://github.com/langchain-ai/deepagents/tree/c3a6f03ad18c8f71b146861b238bd0eb8c1fd33c/examples/rubric_middleware) 進入官方範例清單 | [10 教材審稿](../notebooks/Lab10_rubric_revision.ipynb) 示範限制迭代次數 | 分辨首次合格、退修成功、預算用完 |
| [Robin / open-swe](https://github.com/langchain-ai/open-swe/tree/226aeb3c7214fc8793c03b5581dde6b42397921a) 包含 PR 審查與驗證 | [11 程式碼審查](../notebooks/Lab11_pr_review.ipynb) 聚焦可獨立測試的 Python 靜態檢查 | 只回報本次增加的兩類問題，不執行外來程式 |
| [官方 Text-to-SQL](https://github.com/langchain-ai/deepagents/tree/c3a6f03ad18c8f71b146861b238bd0eb8c1fd33c/examples/text-to-sql-agent) 示範跨工具查詢 | [12 營運分析](../notebooks/Lab12_sales_analytics.ipynb) 針對固定報表改用型別化參數 | 取消單、退款、越權參數與不同計價單位 |

## 下次備課如何更新

從 repo 根目錄執行。腳本只讀取 GitHub 公開 API，預設選最近 30 個完整 UTC 日，輸出 Markdown 至終端，不會改動教材。

```bash
uv run --locked python scripts/project_signals.py
uv run --locked python scripts/project_signals.py --until 2026-12-17
```

指定日期只固定提交區間，Stars、封存狀態與預設分支依查詢當下為準。單擊表格中的提交數可查原始 API，使用每頁一筆的回應標頭 Link 中的 last 頁碼計數。保留舊快照才有辦法比較 Star 淨變化。替換 Lab 08 輸入前，記得把區間、封存數與測試期待一併核對。
