# 課程 2｜企業資料代理實戰：MCP、Agentic RAG 與安全 Text-to-SQL（12 小時）

> **副標**：把 AI 真正安全接進企業內部——用 LangChain 1.x 內建 MCP 串接工具、用權限感知 Agentic RAG 消滅幻覺、用參數化 SQL Agent 產出可稽核營運報表。

---

## 一、課程基本資訊

- **總時數**：12 小時（4 個單元 × 3 小時）
- **目標學員**：後端工程師、資料工程師、正在評估或導入企業知識庫／報表問答／內部系統整合的開發者
- **先修要求**：具備 Python 基礎與基本 SQL 概念；建議先上過課程 1 或熟悉基本 LangGraph 節點與狀態概念
- **開課熱度與定位**：**企業導入最快看到 ROI 的剛需爆款課**，切中 2026 最熱門的 MCP 標準化、進階 RAG 與資料查詢資安痛點
- **核心環境**：Python 3.12 + `uv sync --locked`（含 MCP Python SDK、LangChain 1.7.0 內建 MCP、SQLite）

---

## 二、學完這門課，學員能帶走什麼？

1. **掌握 2026 最新 MCP 開發實務**：避開已封存的舊套件，直接用 MCP Python SDK 與 LangChain 1.x 內建 MCP 串接多個企業微服務，正確處理逾時與資料缺失。
2. **升級為「權限與版本感知」的 Agentic RAG**：清楚區分「找得到（檢索）」與「可以看（授權）」，實作強制原文引用、生效日過濾與規則衝突轉人工。
3. **打造防越權的 Text-to-SQL 營運分析助理**：學會用唯讀權限、參數化安全查詢與帳戶隔離，避開 LLM 亂寫 SQL 算錯退款、取消單或撈出別部門機密的致命雷區。

---

## 三、對應 Repo 現有素材（就緒度 85%）

| 類型 | 素材檔案 | 本課用途 |
|---|---|---|
| **書稿教材** | [`Ch16_AgenticRAG.md`](../manuscript/Ch16_AgenticRAG.md)、[`Ch17_SQLagent.md`](../manuscript/Ch17_SQLagent.md) | Unit 2 & Unit 4 理論核心 |
| **實戰 Lab** | [`Lab05_mcp_inventory.ipynb`](../notebooks/Lab05_mcp_inventory.ipynb) | Unit 1 雙倉庫存與調貨 MCP 服務 |
| **實戰 Lab** | [`Lab07_policy_rag.ipynb`](../notebooks/Lab07_policy_rag.ipynb) | Unit 2 差旅補助知識庫（角色＋生效日＋引用） |
| **實戰 Lab** | [`Lab12_sales_analytics.ipynb`](../notebooks/Lab12_sales_analytics.ipynb) | Unit 4 門市營運分析安全 SQL Agent |
| **專案範本** | [`projects/book_assistant/`](../projects/book_assistant/README.md) | Unit 3 可引用章節與行號的技術文件助理 |
| **官方導讀** | [`02-deploy-mcp-docs-agent.md`](../deepagents-examples-guide/02-deploy-mcp-docs-agent.md) | Unit 1 & 3 MCP 文件查詢代理架構拆解 |
| **官方導讀** | [`06-text-to-sql-agent.md`](../deepagents-examples-guide/06-text-to-sql-agent.md) | Unit 4 Deep Agents 版 Text-to-SQL 進階設計 |
| **官方導讀** | [`07-llm-wiki.md`](../deepagents-examples-guide/07-llm-wiki.md) | Unit 3 持久維基（ingest / query / lint）思維 |

---

## 四、12 小時逐小時課程規劃

### Unit 1（Hour 1–3）｜MCP（Model Context Protocol）實戰與工具可靠性

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 1** | **MCP 為什麼成為 2026 工具串接標準？**<br>・MCP Host / Client / Server 架構、Resources / Tools / Prompts 三大原語<br>・生態避坑：為什麼不要再抄舊的 `langchain-mcp-adapters`？（參考 `trend-research/README.md` 查核紀錄）<br>・剖析官方 `deploy-mcp-docs-agent` 如何強制「先查文件再回答」 | `trend-research/README.md`<br>`02-deploy-mcp-docs-agent.md` |
| **Hour 2** | **動手寫 MCP Server 與 LangChain 1.x 內建 MCP 串接**<br>・用 MCP Python SDK 定義型別化 Tool Schema 與錯誤回傳格式<br>・在 LangChain / LangGraph 中同時掛載多個 MCP Server | `Lab05_mcp_inventory.ipynb` 前半 |
| **Hour 3** | **實作：雙倉庫存與調貨系統（真實網路故障演練）**<br>・同時查詢桃園倉與台中倉兩個 MCP 服務<br>・🩸 **關鍵工程紀律**：在結構化回傳中嚴格區分「有庫存」、「零庫存（缺貨）」、「未盤點」與「查詢逾時」，杜絕 LLM 把逾時腦補成 0 | **實作**：`Lab05_mcp_inventory.ipynb` |

- **Unit 1 驗收標準**：完成 Lab 05，能在測試中明確分辨正常庫存、零庫存與逾時三種結果，且系統不會在未拿到確切盤點前錯誤承諾調貨。

---

### Unit 2（Hour 4–6）｜從靜態 RAG 到 Agentic RAG：權限、版本與可稽核引用

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 4** | **為什麼傳統 RAG 上線後常被業務退貨？**<br>・靜態 Retrieve-then-Generate 的五大死穴：權限外洩、撈到過期規章、查詢詞不精準、找不到還硬編<br>・Agentic RAG 狀態圖設計：Query Rewriting、Retrieve、Grade Documents、Fallback / Abstain | `Ch16_AgenticRAG.md`<br>`Ch16_AgenticRAG.ipynb` |
| **Hour 5** | **拆分「可以看」與「找得到」：企業知識庫權限與版本過濾**<br>・在檢索前做 Metadata 前置過濾（Role / Department / Effective Date），絕不靠 Prompt 叫 LLM 忽略機密<br>・引用來源驗證（原文段落＋文件版本）與衝突偵測（兩份規章打架時轉人工） | `Lab07_policy_rag.ipynb` 前半 |
| **Hour 6** | **實作：企業差旅補助政策知識庫（邊界日期與衝突測試）**<br>・跑通 Lab 07：將入住日從 6/30 改為 7/1 驗證新舊版本切換<br>・驗證低權限角色看不到主管補助、無相關政策時正確拒答而非幻覺編造 | **實作**：`Lab07_policy_rag.ipynb` |

- **Unit 2 驗收標準**：通過 Lab 07 的四項自動化檢核——角色權限、生效日切換、精確原文引用、以及規則衝突轉人工路徑。

---

### Unit 3（Hour 7–9）｜可維護知識中樞：書稿檢索助理與持久 LLM Wiki

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 7** | **精準定位型知識庫實戰：剖析 `projects/book_assistant`**<br>・不是所有知識庫都需要先上向量資料庫！精準關鍵字／混合檢索＋章節行號回傳的實務價值<br>・閱讀並執行 `ask.py` 與 `test_ask.py`，理解如何為檢索系統寫回歸測試 | `projects/book_assistant/ask.py`<br>`projects/book_assistant/test_ask.py` |
| **Hour 8** | **把內部知識助理暴露成 MCP Server（串聯 Unit 1 + Unit 2）**<br>・動手為 `book_assistant` 包一層 MCP Tool（輸入查詢詞與章節篩選，回傳原文、檔名與行號）<br>・讓 Agent 透過 MCP 查證技術問題並附帶可點擊來源 | 延伸實作（待補 1 份薄包裝範例） |
| **Hour 9** | **持久維基（LLM Wiki）架構設計：讓知識庫自己保持新鮮**<br>・逐段導讀 `07-llm-wiki.md`：Script-first 思維與 `ingest`（匯入）、`query`（查詢）、`lint`（健檢矛盾與過期）三模式<br>・討論：企業內部 Confluence / Notion / Markdown 文件如何導入定期 `lint` 流程 | `07-llm-wiki.md` |

- **Unit 3 驗收標準**：能透過 MCP 呼叫本地文件查詢服務，回傳包含檔名與行號的精準引用，並設計出一個簡易知識庫 `lint` 檢查規則。

---

### Unit 4（Hour 10–12）｜安全 Text-to-SQL 與企業營運報表分析 Agent

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 10** | **Text-to-SQL 的架構與血淚安全防線**<br>・LangGraph SQL Agent 核心迴圈：List Tables → Get Schema → Generate Query → Check Query → Execute → Format<br>・🩸 **血淚教訓**：絕不讓 Agent 持可寫權限直連生產庫！唯讀帳號、白名單資料表、查詢列數與超時上限<br>・剖析 `06-text-to-sql-agent.md` 如何結合 Planning + Skills 寫出複雜分析查詢 | `Ch17_SQLagent.md`<br>`06-text-to-sql-agent.md` |
| **Hour 11** | **固定報表 vs 自由查詢：型別化參數化 SQL 設計**<br>・什麼時候該放棄「讓 LLM 自由生成 SQL」，改用型別化工具＋參數化查詢？<br>・商業邏輯地雷拆解：取消單排除、退款扣減、跨門市帳戶隔離、不同計價單位（盒 vs 箱）換算 | `Lab12_sales_analytics.ipynb` 前半 |
| **Hour 12** | **期末綜合實戰：門市營運分析與防越權稽核系統**<br>・完成 Lab 12：核對退款淨額、門市排名、注入越權參數（試圖跨帳號查詢）驗證攔截<br>・延伸選做：開啟 Gemini 模式整合自然語言提問 → 參數化查詢 → 結構化營運報表輸出 | **實作**：`Lab12_sales_analytics.ipynb` |

- **Unit 4 驗收標準**：通過 Lab 12 所有業務口徑驗證（取消單、退款、計價單位）與安全驗證（越權參數拒絕）。

---

## 五、講師備課提醒與待補項目

- **既有素材涵蓋率 85%**，理論與三個核心 Lab（05、07、12）全部已驗證可離線執行。
- **建議補強（約 0.5 天備課量）**：
  1. 在 `projects/book_assistant/` 下新增一份約 60 行的 `mcp_server.py`，示範把既有的 `ask.py` 搜尋函式暴露成標準 MCP Server，讓 Unit 3 的實作閉環更完整。
  2. 為 Unit 4 準備一張「自由 Text-to-SQL vs 型別化參數工具」的企業選型決策矩陣投影片，企業主管會非常有感。

---

## 六、半導體業進階情境延伸（企業內訓／高複雜度案例替換指南）

針對半導體業大量異質文件、供應鏈系統與營運報表需求，本課四個單元可直接銜接 [`semiconductor-scenarios.md`](semiconductor-scenarios.md) 的高複雜度場景：

| 原課堂單元與基底 Lab | 半導體進階替換情境 | 增加的真實工程複雜度 |
|---|---|---|
| **Unit 1（`Lab05` 雙倉 MCP）** | **跨廠關鍵耗材（光阻／特氣／載板）WMS + ERP MCP（S1）** | 除「有庫存／零庫存／逾時」外，額外區分 **IQC 待檢品（Pending QA）** 與 **已預留急單（Allocated）**，並處理瓶／加侖／鋼瓶多單位換算 |
| **Unit 2（`Lab07` 政策 RAG）** | **MSDS / COA / 製程 Spec / PCN 技術材料知識庫（S3）** | 加入 **NDA 客戶隔離（`customer_scope`）**、製程節點（N3/N5/CoWoS）與版本生效日過濾；面對跨頁 COA 金屬雜質（ppb）數值表維持表格結構保真與頁碼引用 |
| **Unit 3（`book_assistant` + `llm-wiki`）** | **文管中心（DCC）知識維基自動 `lint`（S3）** | 新版 PCN / SOP 匯入時自動掃描關聯文件，揪出「仍引用廢止規格」或「兩份製程文件溫度上限矛盾」的隱藏合規地雷 |
| **Unit 4（`Lab12` 安全 SQL）** | **跨廠良率／客訴批次與客戶專屬交期安全查詢（S5）** | 以型別化參數 SQL 查詢 Wafer Yield、Scrap Rate、RMA 退貨率與交期，確保客戶帳號隔離與防越權參數注入 |

> 若需深入打通 **Email / Slack / Microsoft Teams 客規問答與三級自動回覆**，請直接接續 **[課程 8｜半導體技術材料知識庫與客規問答系統實戰](08-semiconductor-kb-omnichannel-spec-qa.md)**。
