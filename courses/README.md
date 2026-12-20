# 2026 AI Agent 實戰系列課程（6 門 × 12 小時）

本目錄收錄依 **2026 年台灣與國際 AI 工程師市場需求** 規劃的 **6 門 12 小時實戰課程**（總計 72 小時完整學程）。每門課皆可獨立開班，也可串聯為系統化培訓路徑，並直接整合本 repo 已驗證的 **LangChain 1.7.0 / LangGraph 1.3.5 / Deep Agents 0.7.53** 教學環境、18 章繁中書稿、12 份實作 Notebook 與 16 篇官方範例逐段導讀。

> 教學環境一律使用專案根目錄的 `uv sync --locked --python 3.12` 重建，核心 Lab 皆提供**離線可驗收模式**與**線上模型延伸段落**，確保實體課堂、企業內網或低預算工作坊都能穩定跑通。

---

## 一、六門 12 小時課程一覽

| 課程 | 課綱文件 | 市場定位與 2026 趨勢切入點 | 適合對象 | 現有素材就緒度 |
|---|---|---|---|---|
| **課程 1** | [01 LangGraph 狀態圖與可恢復企業工作流](01-langgraph-durable-workflows.md) | 2026 台灣工程師詢問度最高地基課：Stateful Agent、HITL、Durable Execution | 會 Python 與基本 LLM API 的工程師 | **95%**（可直接開課） |
| **課程 2** | [02 企業資料代理：MCP、Agentic RAG 與安全 Text-to-SQL](02-mcp-agentic-rag-sql.md) | 企業最快看到 ROI 的三大剛需：標準化 MCP、權限控管 RAG、防越權 SQL | 後端／資料工程師、企業內部開發團隊 | **85%**（微調即可開課） |
| **課程 3** | [03 Multi-Agent 系統架構與 Deep Research 實戰](03-multi-agent-deep-research.md) | 熱門複雜系統架構：Subgraphs、`Send` 平行扇出、跨對話 Store 與引用查核 | 需處理多步驟研究與多代理協作的開發者 | **80%**（補 1 份期末範本即可） |
| **課程 4** | [04 Harness 與 Context Engineering：Deep Agents 與 Skills](04-harness-context-engineering.md) | 2026 新工程典範：從 Prompt 轉向 Context、Middleware、權限邊界與 `SKILL.md` | 想拆開框架黑盒、打造可控數位員工的工程師 | **70%**（需補 2 份實作練習） |
| **課程 5** | [05 從零打造你的 Claude Code：自主 Coding Agent 與自動 PR 審查](05-build-your-own-claude-code.md) | 開發者付費意願最高的爆款主題：Plan→Implement→Verify→Deliver、Sandbox、Ralph 模式 | 全端／後端工程師、技術主管、AI 工具開發者 | **65%**（需補 3 份 CLI 實作） |
| **課程 6** | [06 AI Agent 生產上線全攻略：測試、Eval、資安與多租戶部署](06-agent-eval-security-production.md) | 企業導入最後一哩路與 B2B 高單價課：CI 測試、Eval 優化迴圈、紅隊防護、容器部署 | Tech Lead、資安／平台工程師、企業導入團隊 | **65%**（需補 Eval 與部署範本） |

---

## 二、課程依賴與學習路徑

```mermaid
flowchart LR
    C1["課程 1（12h）<br/>LangGraph 狀態圖與<br/>可恢復工作流"]
    C2["課程 2（12h）<br/>MCP、Agentic RAG<br/>與安全 Text-to-SQL"]
    C3["課程 3（12h）<br/>Multi-Agent 協作與<br/>Deep Research"]
    C4["課程 4（12h）<br/>Harness & Context<br/>Deep Agents / Skills"]
    C5["課程 5（12h）<br/>打造你的 Claude Code<br/>Coding & PR Agent"]
    C6["課程 6（12h）<br/>測試、Eval、資安<br/>與生產環境部署"]

    C1 --> C2
    C1 --> C3
    C1 --> C4
    C4 --> C5
    C2 --> C6
    C3 --> C6
    C5 --> C6
```

### 推薦選課組合

- **新手打底組合（24h）**：課程 1 → 課程 2（從零建立 Agent 基礎並直接接軌企業文件與資料庫）
- **軟體工程師爆款組合（24h）**：課程 4 → 課程 5（徹底搞懂 Harness 並親手做出自己的終端 Coding Agent）
- **企業 AI 架構師完整學程（72h）**：課程 1 → 2 → 3 → 4 → 5 → 6（縱向打通 Runtime → Framework → Harness → Production）

---

## 三、統一 12 小時排課規格

每門課程皆拆分為 **4 個 3 小時單元（Unit 1–4）**，每個單元固定包含 **「核心觀念（60–75 分鐘）＋ 帶做／除錯 Lab（90–105 分鐘）＋ 驗收與踩坑覆盤（15–20 分鐘）」**，可無痛套用以下三種班制：

| 開班形式 | 時程切分 | 建議課後作業安排 |
|---|---|---|
| **週末／企業全日工作坊** | 2 天 × 6 小時（Day 1：Unit 1–2；Day 2：Unit 3–4） | Day 1 晚上開放延伸挑戰題，Day 2 下午做期末成果 Demo |
| **平日夜間／線上直播班** | 4 週 × 每週 3 小時（每週 1 個 Unit） | 每週交 1 份通過自動化驗證的 Notebook／腳本，第 4 週整合展示 |
| **線上錄播＋專案制課程** | 4 大章節（約 24–32 支 15–25 分鐘短影片） | 搭配本 repo 離線驗證腳本與 GitHub PR 繳交期末專案 |

---

## 四、開課順序建議與待補齊素材清單（備課 Roadmap）

為了用最小備課成本最快開課，建議依素材就緒度分三波推出，並按需補齊以下專案／Notebook：

### 第一波（立即可開）：課程 1 ＋ 課程 2
- **課程 1**：所有書稿（`Ch01`–`Ch11`, `Ch13`）與實作（`Lab01`, `Lab02`, `Lab03`, `Lab06`）皆已齊備。
  - 建議補強：補充 1 份「Streaming + Time Travel 狀態回溯除錯」小型練習（可直接從 `notebooks/Ch10_Streaming與事件流.ipynb` 與 `notebooks/Ch11_HumanInTheLoop與interrupts.ipynb` 抽題合併）。
- **課程 2**：書稿（`Ch16`, `Ch17`）、實作（`Lab05`, `Lab07`, `Lab12`）、專案（`projects/book_assistant`）與導讀（`02`, `06`, `07`）均已到位。
  - 建議補強：為 `projects/book_assistant` 加上 1 份「將書稿搜尋包裝成 MCP Server」的銜接範例，串起 Unit 1 與 Unit 3。

### 第二波（流量與差異化主打）：課程 4 ＋ 課程 5
- **課程 4**：已有 `Lab04`, `Lab09`, `Lab10` 與導讀 `05`, `14`。
  - 建議補強：
    1. `Lab13`：同一個任務分別用「手刻 LangGraph → `create_agent` → `create_deep_agent`」三層實作對照表（呼應全書護城河）。
    2. `Lab14`：可攜式數位員工打包練習（以資料夾＋`SKILL.md`＋權限規則切換兩種工作職能）。
- **課程 5**：已有 `Lab11`（PR 審查）與導讀 `03`, `11`, `12`, `13`。
  - 建議補強：
    1. `projects/mini_coding_agent/`（分 3 個檢查點分支或資料夾）：
       - Checkpoint A：唯讀探索＋`write_todos` 規劃器
       - Checkpoint B：檔案修改＋`pytest` 驗證迴圈＋危險指令 HITL Approval
       - Checkpoint C：掛載 `AGENTS.md` / `SKILL.md` 與 Ralph Fresh-Context 迴圈

### 第三波（完整學程閉環＋B2B 企業內訓）：課程 3 ＋ 課程 6
- **課程 3**：已有 `Ch06`, `Ch12`, `Ch14`, `Ch15`、`Lab08`, `Lab09` 與導讀 `01`, `09`, `10`。
  - 建議補強：1 份「離線／線上雙軌 Deep Research 期末專題骨架」（整合 `think_tool`、研究預算上限與引用驗證）。
- **課程 6**：已有 `Ch18`、防禦型實作（`Lab02`, `Lab04`, `Lab10`, `Lab12`）與導讀 `08`, `15`, `16`。
  - 建議補強：
    1. 1 份 `eval/` 範例：以 `pytest` 跑離線單元回歸＋Rubric 評分腳本（對應 `better-harness` 簡化版）。
    2. 1 份紅隊攻擊測試集（Prompt Injection、越權查單、路徑穿越寫入）與對應 Middleware 防護。
    3. 1 份 FastAPI SSE Streaming + Dockerfile 最小可部署範本。

---

## 五、為什麼這套課不會過時？（2026 生態查核原則）

本系列選題依循 [`trend-research/README.md`](../trend-research/README.md) 的維護訊號紀律：
- **避開已封存舊範例**：不教已封存的 `langchain-mcp-adapters`、`open_deep_research`、`rag-from-scratch` 舊寫法，全面改用 **LangChain 1.x 內建 MCP**、**現行 Retrieval 設計** 與 **Deep Agents Harness**。
- **開課前例行檢查**：每次開班前執行下列指令確認教材與套件狀態：

```bash
uv run --locked python scripts/check_notebooks.py
uv run --locked python -m unittest discover -s projects/book_assistant -v
uv run --locked python scripts/project_signals.py
```

---

## 六、半導體產業專題延伸（課程 7–8 與 8 大複雜情境案例總庫）

除上述 6 門跨產業核心實戰課（保留完整通用教學設計、適合公開招生）外，本目錄亦針對 **晶圓代工、先進封測（OSAT）、IC 設計、半導體材料與設備商** 的真實高複雜度痛點，擴充了一套專為竹科／中科／南科企業內訓與高階實戰班設計的半導體產業系列（合計 **8 門 × 12 小時 = 96 小時**）：

### 半導體專題文件與兩門專屬 12 小時課程

| 文件／課程 | 路徑 | 涵蓋核心應用與複雜場景 |
|---|---|---|
| **情境總庫** | [semiconductor-scenarios.md](semiconductor-scenarios.md) | 深度拆解 **8 大高複雜度半導體實戰案例（S1–S8）**：供應鏈斷鏈與跨廠調撥、8D 報告生成與 CAPA 核決、MSDS/COA/客規知識庫索引、製程技術老師傅 AI 徒弟與跨廠 Commonality 共因分析、Email/Slack/Teams 客規問答三級自動回覆、PCN/ECN 變更評估、STDF/Wafer Map 良率 Coding Agent、PIP 無外網地端部署與紅隊攻防 |
| **課程 7（12h）** | [07 半導體製造 AI Agent 實戰：8D 報告、製程老師傅與供應鏈調撥](07-semiconductor-process-8d-supplychain.md) | 整合 S1 + S2 + S4：多廠耗材 MCP 與防重複調撥、老師傅 `SKILL.md`＋`Store`＋跨廠共因分析、跨週持久化 8D 狀態機（Prover-Verifier 5-Why＋Hold Lot HITL＋`RubricMiddleware` 攔截敷衍對策） |
| **課程 8（12h）** | [08 半導體技術材料知識庫與 Email / Slack / Teams 客規問答系統](08-semiconductor-kb-omnichannel-spec-qa.md) | 整合 S3 + S5 + S6 + S8：NDA 權限與生效版本表格保真 RAG、`llm-wiki` 規格衝突 `lint`、PCN 變更衝擊多代理評估、Email/Slack/Teams 多渠道統一接入＋三級風險分流＋FAE 審核卡＋PIP 紅隊與地端模型 Eval |

### 既有 6 門課 × 半導體情境對應方式

課程 1 至課程 6 文末皆已補上 **「六、半導體業進階情境延伸」** 對照表：
- **公開跨產業班**：照原教案使用《阿琴的四十五分鐘》＋官方範例，最後穿插半導體對照架構擴大受眾共鳴。
- **半導體企業內訓包班**：可依部門需求直接選開 **課程 7**（製造／品保／資材）、**課程 8**（FAE／業務支援／文管／IT），或以 **課程 1–6 為技術骨幹＋將期末專題全面切換為 S1–S8 半導體情境**。

### 8 份半導體高複雜度實作 Notebook（全離線逐格驗證通過）

| 編號 | Notebook 路徑 | 涵蓋核心技術與半導體樣本 |
|---|---|---|
| **S1** | [Semi01_supply_chain_dispatch.ipynb](../notebooks/Semi01_supply_chain_dispatch.ipynb) | 三廠 FastMCP 倉儲＋單位換算＋車規替代料防呆＋HITL＋ERP 斷線冪等恢復 |
| **S2** | [Semi02_8d_report_workflow.ipynb](../notebooks/Semi02_8d_report_workflow.ipynb) | 跨天 Checkpointer＋反序 Hold Lot HITL＋Prover-Verifier 5-Why＋`RubricMiddleware` |
| **S3** | [Semi03_tech_material_kb.ipynb](../notebooks/Semi03_tech_material_kb.ipynb) | MSDS/COA 表格保真＋NDA 權限與生效版本 RAG＋`llm-wiki lint` 衝突與過期健檢 |
| **S4** | [Semi04_process_veteran_copilot.ipynb](../notebooks/Semi04_process_veteran_copilot.ipynb) | `Store` 機台長期記憶＋`Send` 4 路共因分析＋`SKILL.md` 反例切換＋Golden Recipe 防護 |
| **S5** | [Semi05_omnichannel_spec_qa.ipynb](../notebooks/Semi05_omnichannel_spec_qa.ipynb) | Email/Slack/Teams 事件去重＋租戶鎖定＋RAG/MCP/SQL 並查＋三級風險分流＋FAE 審核卡 |
| **S6** | [Semi06_pcn_ecn_impact.ipynb](../notebooks/Semi06_pcn_ecn_impact.ipynb) | PCN 跨部門 `Send` 評估＋紅燈違約預警＋LTB 冷鏈儲位與 6 個月效期警報＋三語草稿 |
| **S7** | [Semi07_yield_coding_agent.ipynb](../notebooks/Semi07_yield_coding_agent.ipynb) | 197 顆 Die 合成 Wafer CSV＋ASCII 熱力圖＋AST PIP 防外洩審查＋沙盒 TDD＋Ralph 迴圈 |
| **S8** | [Semi08_pip_security_eval_deploy.ipynb](../notebooks/Semi08_pip_security_eval_deploy.ipynb) | 8 題 PIP 紅隊攻防＋Train/Holdout Eval Scorecard＋地端 vLLM 政策檢查＋12 項 Go-Live 稽核 |
