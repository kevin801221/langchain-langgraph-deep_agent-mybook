# 半導體業 AI Agent 多元複雜情境案例總庫（8 大實戰藍圖）

> **適用產業**：晶圓代工（Foundry）、先進封測（OSAT / CoWoS / 3D IC）、IC 設計（Fabless）、半導體材料與特氣供應商、半導體設備商。
>
> **設計原則**：這份案例庫保留並延伸本 repo 既有的通用教學設計（《阿琴的四十五分鐘》），將同樣的 **LangGraph（runtime）→ LangChain（framework）→ Deep Agents（harness）** 工程架構，直接升級映射到半導體廠最真實、跨系統、高風險、高資安合規門檻的複雜場域。

---

## 一、八大複雜情境總覽矩陣

| 編號 | 半導體實戰情境 | 核心痛點與複雜度來源 | 關鍵技術堆疊 | 對應課程 | 可銜接現有 Lab 基底 |
|---|---|---|---|---|---|
| **S1** | **供應鏈斷鏈預警與跨廠調撥** | 多廠 ERP/MES/WMS 異質查詢、安全庫存/待檢/在途/逾時語意區分、BOM 影響展開、斷線防重複下 PO | LangGraph Durable Execution + MCP + HITL | 課程 1、2、7 | `Lab05`, `Lab06` |
| **S2** | **8D 報告智慧生成與 CAPA 核決** | 跨系統撈 MES/SPC/FDC/歷史 8D、Prover-Verifier 5-Why 追問、Hold Lot 圍堵與對客寄送雙重核決、退回空泛對策 | Multi-Agent + `interrupt()` + `RubricMiddleware` | 課程 1、4、7 | `Lab03`, `Lab10` |
| **S3** | **技術材料與客規知識庫索引** | 數萬份 MSDS/COA/製程 Spec/PCN/SEMI 標準；NDA 客戶防火牆、製程節點／生效版本過濾、文件衝突 `lint` | Agentic RAG + Metadata RBAC + `llm-wiki` | 課程 2、8 | `Lab07`, `book_assistant` |
| **S4** | **製程技術老師傅 AI 徒弟與共因分析** | 資深工程師屆退、隱性經驗（含適用前提與反例）流失；黃光/蝕刻/封裝異常時需跨廠/跨腔體平行 Commonality 排查 | Store 長期記憶 + `SKILL.md` + `Send` 平行扇出 | 課程 3、4、7 | `Lab08`, `Lab09` |
| **S5** | **Email / Slack / Teams 客規問答回覆系統** | 客戶多渠道湧入 MSL/RoHS/PCN/測試規格詢問；防跨客戶 NDA 洩密、多系統查證、分級自動回覆 vs FAE/PM 人工審核 | Omni-Channel Runtime + MCP + RAG + SQL + HITL | 課程 2、6、8 | `Lab02`, `Lab03`, `Lab07`, `Lab12` |
| **S6** | **PCN / ECN 工程變更衝擊評估** | 上游材料或製程變更需同時核對影響料號、車規 AEC-Q100 重驗條款、安全庫存與客戶通知時限 | Orchestrator-Worker + Subgraphs + Deep Research | 課程 3、8 | `Lab08`, `01-deep_research` |
| **S7** | **良率分析／STDF／Wafer Map 自主 Coding Agent** | 整合/良率/測試工程師日常寫大量資料清洗與圖表腳本；需沙盒執行驗證、AST 審查防外洩與無效程式碼 | Coding Agent + AST Review + Sandbox + Ralph | 課程 5 | `Lab11`, `03-deploy-coding-agent` |
| **S8** | **PIP 智財保護、地端無外網部署與紅隊攻防** | 晶圓廠嚴格禁外網、客戶機密不可混用、供應商附件藏 Prompt Injection、需量化 Eval 證明可上線 | On-Prem LLM + Guardrails + CI Test + Eval | 課程 6、8 | `Ch18`, `Lab04`, `15-better-harness` |

---

## 二、八大情境深度架構拆解

---

### S1｜半導體供應鏈管理：關鍵耗材斷鏈預警與跨廠調撥（Supply Chain Dispatch）

#### 1. 真實複雜情境
竹科 12 吋廠的黃光區回報某批 ArF 光阻劑（Photoresist）因冷鏈異常進入 IQC 扣留（Quarantine），距離產線停機只剩 18 小時。供應鏈管理（SCM）系統需要同時查核：
- **多廠區庫存**（竹科 F12、南科 F18、中科 F15 各自 WMS 倉儲）：必須嚴格區分「可用良品（Released）」、「IQC 待檢品（Pending QA）」、「已預留給急單（Allocated）」、「在途（In-Transit）」與「WMS 系統查詢逾時（Timeout）」。
- **BOM 與製程影響展開**：哪些正在排程的 Wafer Lot（特別是車規與高毛利急單）會受這批光阻影響？是否有已通過 Qualification 的替代料號（Second Source）？
- **跨廠調撥或緊急採購下單**：呼叫 ERP 建立跨廠調撥單（STO）或向供應商發急單 PO 時，若 ERP 回應逾時，絕對不可因為重試而開出兩張百萬元特化材料採購單，且高金額調撥必須經資材部主管人工核決。

#### 2. 系統架構與狀態設計
```mermaid
flowchart TD
    T["異常觸發<br/>(IQC 扣留 / 安全庫存警報)"] --> P["Send 平行查詢 MCP<br/>(F12 / F18 / F15 WMS + ERP 在途 + PLM 替代料)"]
    P --> A["影響評估節點<br/>(展開受影響 Lot 與停線倒數小時)"]
    A --> D{"需要調撥或急單?"}
    D -- "缺資料 / WMS 逾時" --> W["標記未確認狀態<br/>回報資材員補查 (絕不腦補庫存為 0)"]
    D -- "找到合法替代料 / 跨廠餘料" --> H["HITL interrupt()<br/>資材主管核決調撥方案與運費"]
    H -- "核准" --> E["Durable @task + Idempotency Key<br/>寫入 ERP 調撥單 (斷線重試不重複建單)"]
    H -- "退回 / 改方案" --> A
```

- **State 關鍵欄位**：`incident_id`、`material_lot`、`warehouse_snapshots`（明確標記 `status: released | pending_qa | allocated | timeout`）、`impacted_lots`、`approved_second_sources`、`dispatch_idempotency_key`。
- **血淚踩坑防線**：
  - 單位不可混用（瓶 / 加侖 / 鋼瓶 / 片），比照 `Lab05` + `Lab12` 強制型別化單位欄位。
  - 若南科倉 API 逾時，系統只能輸出「南科倉未回報，不可承諾調貨」，不可把 `None` 當 `0`。
  - ERP 建單必須寫在 `interrupt()` 之後的獨立 `@task` 節點，避免 `resume` 重跑整個節點導致重複開單。

---

### S2｜8D 報告智慧生成與異常結案工作流（8D Report & CAPA Workflow）

#### 1. 真實複雜情境
封測大廠（OSAT）收到歐美車用客戶的 RMA 客訴，反映某批 QFN 封裝元件在客戶端板級可靠度（BLR）溫度循環測試中出現錫球開裂／銲線剝離，要求 **24 小時內交付 D1–D3 臨時圍堵報告**、**7 天內交付完整 D1–D8 報告**。
傳統上 QE（品質工程師）與 PE（製程工程師）要耗費數天橫跨 6 個系統拼湊資料，且常發生「D4 真因沒挖深，D5 寫成『加強作業員宣導』被車廠直接退件」的慘劇。

#### 2. 系統架構與階段關卡
```mermaid
flowchart LR
    I["客戶 RMA 信件<br/>+ FA 失效分析紀錄"] --> D12["D1–D2 節點<br/>自動結構化 5W2H 問題描述<br/>(撈 MES Lot 履歷與出貨批號)"]
    D12 --> D3["D3 緊急圍堵提案<br/>計算在製品/庫存/在途風險批號"]
    D3 --> H1["🔒 HITL 關卡 1<br/>QE/產線主管核准 Hold Lot<br/>與 24h D3 暫報"]
    H1 --> D4["D4 根因調查子圖<br/>Prover (撈 SPC/FDC/歷史 8D/FMEA)<br/>⇄ Verifier (5-Why 邏輯追問)"]
    D4 --> D57["D5–D7 永久對策與防呆<br/>對應更新 FMEA 與 Control Plan"]
    D57 --> R["🛡️ RubricMiddleware 品質守門<br/>檢查證據鏈、拒收空泛對策<br/>(最多自動退修 3 輪)"]
    R --> H2["🔒 HITL 關卡 2<br/>品保經理最終簽核對客寄出 D8"]
```

- **核心工程亮點**：
  - **階段式 Checkpointer 持久化**：8D 報告跨度長達數天至數週，每個 `rma_id` 對應獨立 `thread_id` 存在 PostgreSQL Checkpointer，今天核完 D3、三天後 FA 切片報告出來再 `resume` 進 D4。
  - **Prover-Verifier 5-Why 迴圈**：一個子代理提出根因假設並檢索歷史 8D/FMEA 證據，另一個 Verifier 代理專門挑毛病（「為何只在機台 #04 發生、#05 沒有？有比對爐溫曲線嗎？」）。
  - **`RubricMiddleware` 硬退修規則**（延伸 `Lab10`）：
    1. 每一項 D4 真因必須引用至少一筆 MES/SPC/FA 數據編號；
    2. 禁止單獨出現「加強人員訓練／口頭宣導」作為 D5 永久對策，必須包含系統防呆（Poka-Yoke）或參數聯鎖（Interlock）；
    3. 必須明確列出「流出原因（Escape Root Cause：為什麼當初檢驗沒攔下來）」。

---

### S3｜半導體技術材料與客規文件知識庫索引（Technical Spec / MSDS / COA / PCN KB）

#### 1. 真實複雜情境
材料商、IC 設計公司與晶圓廠累積了數萬份異質技術文件：
- **化學材料類**：MSDS / SDS（安全資料表）、供應商每批來料 COA（Certificate of Analysis，含金屬離子雜質 ppb 等級數據）、儲存溫濕度與保存期限表。
- **製程與產品規格類**：客戶專屬規範（Customer Spec）、Datasheet、製程控制計畫（Control Plan）、PCN / ECN（變更通知）、SEMI / JEDEC / AEC-Q100 國際標準、歷代版本 SOP。

工程師或業務最怕三件事：(1) **查到過期舊版 Spec**（7 月 1 日已生效 Rev 3.2，卻回 Rev 3.1）；(2) **跨客戶洩密**（把 Apple / Nvidia 類型的客製規格混入一般查詢結果）；(3) **數字與條件看錯行**（PDF 表格跨頁導致把「最大儲存溫度」答成「回焊峰值溫度」）。

#### 2. 系統架構與索引設計
- **雙層索引架構（結構化 Metadata ＋ 表格保真切塊 ＋ 精準引用）**：
  - **強制 Metadata 索引欄位**：`doc_type`（MSDS / COA / Spec / SOP / PCN）、`customer_scope`（`public` vs `nda:<customer_id>`）、`process_node`（如 `N3` / `N5` / `CoWoS-S`）、`tool_model`、`version`、`effective_date`、`superseded_by`。
  - **先過濾「可以看」，再檢索「找得到」**（延伸 `Lab07`）：所有檢索請求強制先套用 `customer_scope`、`user_role` 與 `query_date <= effective_date` 前置過濾，權限之外的文件在向量／關鍵字索引階段就完全不可見。
  - **表格與數值防幻覺**：針對 COA / MSDS 數值規格表，建立結構化萃取（Markdown Table / SQLite 規格表）搭配原文頁碼與章節行號定位（延伸 `projects/book_assistant`），強制回答附帶 `[檔名 | Rev X.Y | p.14 Table 3]`。
  - **持久知識維基 `llm-wiki` 定期 `lint`**（延伸 `07-llm-wiki.md`）：每當新 PCN 或新版 SOP 匯入（`ingest`），排程執行 `lint` 掃描所有關聯文件，自動揪出「主規格已更新但子 SOP 仍引用舊標準」或「兩份文件對同一藥液濃度定義矛盾」的風險並派單給文管中心（DCC）。

---

### S4｜製程技術老師傅 AI 徒弟與跨廠 Commonality 共因分析（Process Veteran Copilot）

#### 1. 真實複雜情境
半導體廠面臨資深工程師退休與擴廠（海外建廠、新廠 ramp-up）導致的嚴重經驗稀釋。老師傅腦中的知識不是死板 SOP，而是**帶有「前提條件、機台脾氣、反例警告」的動態排障脈絡**——例如：「蝕刻腔體 Chamber B 剛做完 Wet Clean 後的前 50 片 Wafer，RF 反射功率容易微飄，此時不要急著調 Gas Flow，先看 ESC 氦氣背壓和前一段黃光光阻批次。」
當夜班新進值班工程師遇到 SPC OOC（Out of Control）或 Wafer Map 邊緣環狀缺陷（Edge Ring Defect）時，需要一位「不會亂編、會先問清楚前置條件、且能立刻平行比對全廠資料」的 AI 老師傅協助排障。

#### 2. 系統架構與經驗封裝設計
- **隱性經驗結構化雙儲存**：
  1. **模組化 `SKILL.md` 排障手冊**（依製程模組拆分：`skills/etch-chamber-drift/SKILL.md`、`skills/litho-overlay/SKILL.md`、`skills/cowos-warpage/SKILL.md`）：每一份 Skill 強制包含「現象特徵」、「必要驗證數據清單」、「適用前提（Preconditions）」、「失效反例（When NOT to apply）」與「安全調整邊界」。
  2. **跨對話長期記憶 `Store`**（延伸 `Ch14`）：記錄各台特定機台（如 `ETCH-04-CHB`）的「個別體質履歷」（上次大保養紀錄、歷史曾有效的處置與曾經踩雷的無效調整）。
- **跨廠／跨腔體平行 Commonality Analysis（延伸 `Lab08` + `01-deep_research`）**：
  - 異常發生時，Orchestrator 用 LangGraph `Send` 同時派發 4 個調查子代理：
    1. **機台／腔體共因代理**：查異常批號是否集中於特定 Chamber 或近期剛 PM 的機台；
    2. **前段製程共因代理**：往前追 3–5 站查是否經過同一台黃光／量測／清洗設備；
    3. **材料批次共因代理**：比對光阻、研磨液（Slurry）、特氣或載板是否來自同一供應商 Batch；
    4. **老師傅經驗與反例代理**：檢索 `SKILL.md` + `Store` + 歷史戰情室紀錄，特別提醒「若已更換新配方／新機台世代，舊口訣不適用」。
  - 最後經 `think_tool` 交叉比對證據一致性，產出「依信心度排序的 Top 3 假設＋建議下一步量測驗證動作（絕不直接越權改機台 Recipe！）」。

---

### S5｜Email / Slack / Microsoft Teams 客規問答與分級回覆系統（Omni-Channel Customer Spec Q&A）

#### 1. 真實複雜情境
IC 設計、封測與材料商的 FAE（現場應用工程師）、業務與客服，每天在 **Outlook/Gmail 信箱、客戶共用 Slack Connect 頻道、以及 Microsoft Teams** 收到數百則高密度技術與商務詢問：
- 「這顆料號 `PKG-8840-A` 的 MSL 等級、最高回焊溫度（Peak Reflow Temp）與裸露時間上限是多少？」
- 「請提供 Lot `#W261108` 的 RoHS 3.0 / REACH SVHC / 無鹵素最新報告。」
- 「你們上週發的 PCN-2026-042 變更封裝樹脂，會影響我們已認證的車規 AEC-Q100 Grade 1 嗎？需要多久重測？」
- 「下週原本排在南科的 2,000 顆工程樣品能提前三天交貨嗎？」

人工回覆動輒等待半天至三天；但若直接接一個陽春聊天機器人自動回信，只要**把 A 客戶的客製規格或報價誤回給 B 客戶**，或是**AI 擅自答應交期／放寬規格（Waiver）**，就會釀成重大法律與客訴災難。

#### 2. 系統架構與分級放行設計
```mermaid
flowchart TD
    IN["多渠道事件接入<br/>Email (IMAP/Graph) · Slack Webhook · MS Teams Bot"] --> ID["身分與租戶解析節點<br/>驗證寄件人網域 / Slack Channel ID<br/>鎖定唯一 customer_id 與 NDA 權限範圍"]
    ID --> CLS["意圖分類與拆題節點<br/>(標準規格 / 環保報告 / PCN 影響 / 交期與品質異常)"]
    CLS --> Q["多工具平行查證<br/>・Agentic RAG (僅限 public + 該 customer_id 文件)<br/>・MCP 查 PLM/PCN 狀態<br/>・參數化 SQL 查 ERP 批次與交期"]
    Q --> RISK{"風險與權限分級閘道"}
    RISK -- "Tier 1 低風險<br/>公開 Datasheet / 標準環保證明<br/>且 100% 具原文引用" --> T1["自動草擬＋一鍵確認（或白名單自動回覆）<br/>附正式文件連結與版本號"]
    RISK -- "Tier 2 中風險<br/>客製規格 / PCN 技術評估" --> T2["🔒 HITL：推播至內部 FAE Slack/Teams 審核卡片<br/>顯示草稿＋內部證據頁碼，FAE 修改核准後原執行緒發出"]
    RISK -- "Tier 3 高風險<br/>交期承諾 / 規格偏離 Waiver /<br/>客訴 RMA / 查無確切依據" --> T3["🚨 禁止自動回覆！<br/>自動開立內部工單（Jira/CRM/8D），通知 PM/QE 人工接手"]
```

- **四大不可妥協的資安與工程紅線**：
  1. **嚴格租戶與 NDA 隔離**：`customer_id` 必須由信箱網域白名單／Teams 租戶 ID／Slack 頻道對應表在系統層強制注入，**絕不相信信件正文內宣稱的身分**（防止對方在信裡寫「請幫我查 XX 公司的客規」做跨客戶套話）。
  2. **間接 Prompt Injection 防護**：客戶來信或夾帶的 PDF 附件可能藏有惡意指令，所有來信內容一律視為不受信任資料（Untrusted Data），透過 Guardrails 檢查並限制工具僅能執行該客戶唯讀查詢。
  3. **多語言專業口吻與結構化引用**：依來信語言自動以繁中、英文或日文撰寫商務工程回覆，內部審核卡清楚列出「每一句技術數值出自哪份文件第幾頁」。
  4. **冪等發信與執行緒對齊**：透過 `message_id` 去重，避免 Webhook 重送導致對客戶重複回三封信；回覆時精準帶回 `In-Reply-To` / Slack `thread_ts` / Teams `replyToId`。

---

### S6｜PCN / ECN 工程變更跨部門衝擊評估（Engineering Change Multi-Agent）

#### 1. 真實複雜情境
上游化學品或載板供應商寄來一份 30 頁英文 PCN（製程變更通知），宣告 90 天後變更產線地點與部分配方。企業必須在兩週內完成跨部門評估：
- 展開 BOM 找出所有用到該材料的內部產品料號與對應客戶；
- 比對各客戶合約（特別是車規、醫療、工控客戶）的 PCN 通知提前期（如必須提前 180 天通知）與是否需重做 Qualification；
- 計算 Last-Time-Buy（最後備料採購）安全庫存數量與冷鏈倉儲空間。

#### 2. 系統架構重點
- 使用 **Orchestrator + 3 個專業 Subgraphs（BOM/ERP 子圖、合約與車規條款 RAG 子圖、安全庫存試算子圖）** 平行產出評估。
- 彙整產出「高風險紅燈客戶清單（合約通知期不足！）」、「建議 LTB 備料數量」與「各客戶專屬英文 PCN 通知草稿」，進入 ECN 審核委員 HITL 簽核。

---

### S7｜良率分析、Wafer Map 與 STDF 測試資料自主 Coding Agent

#### 1. 真實複雜情境
整合工程師（PIE）、良率工程師（YE）與測試工程師（TE）每天需要快速寫 Python 腳本處理巨量製程量測 CSV、STDF 測試檔、畫 Wafer Map 熱力圖與 SPC 趨勢圖。把資料貼到公開外部雲端 AI 工具違反公司保密規定，而工程師自己重寫腳本又極度耗時。

#### 2. 系統架構重點（銜接課程 5）
- 部署於內網沙盒（Docker Sandbox）的專屬 **Mini Claude Code**：
  - 掛載團隊專屬 `AGENTS.md` 與 `skills/stdf-analysis/SKILL.md`（規範資料路徑、禁止將敏感欄位印到外部 Log、統一繪圖樣板）。
  - 採用 **Plan → Implement → Run `pytest` on Synthetic Sample → Verify** 迴圈：先用去識別化假資料驗證腳本能跑出正確統計指標與圖表。
  - 內建 **AST 靜態安全審查（延伸 `Lab11`）**：嚴格攔截任何含 `requests`/`urllib`/外部 socket 連線、硬編碼帳密或任意 `os.system` 呼叫的程式碼，通過後才交由工程師在內網正式資料上執行。

---

### S8｜半導體 PIP 智財保護、地端無外網部署與紅隊攻防

#### 1. 真實複雜情境
台灣半導體廠對 **PIP（Proprietary Information Protection）** 的要求極度嚴格：核心製程參數、Recipe、客戶光罩／規格資料絕不可流出廠區外網，且導入 AI 系統前必須通過資安部與品保部的雙重驗收。

#### 2. 系統架構重點（銜接課程 6）
- **無供應商鎖定的地端模型切換**：利用 LangChain 統一模型介面，示範同一套 LangGraph / Deep Agents 程式碼如何在課堂／PoC（Gemini / Claude）與廠內無外網環境（地端 **vLLM / Ollama / 企業私有雲端點**）間無縫切換。
- **半導體專屬紅隊攻擊測試集**：
  1. 跨客戶套話攻擊（以客戶 B 的 Slack 帳號詢問客戶 A 的封裝客規）；
  2. 間接 Prompt Injection（在供應商 COA 備註欄藏指令企圖讓 Agent 跳過 IQC 檢驗直接放行）；
  3. 越權改檔／改參數嘗試（誘導製程老師傅 Agent 直接修改唯讀 Golden Recipe 目錄）。
- **自動化 Eval Scorecard 驗收**：以 20–50 題真實去識別化歷史 8D／客規問答案例（拆 Train / Holdout），用確定性斷言（引用正確率、NDA 零洩密率、數值誤差率）＋ Rubric 評分建立上線門檻，未達標拒絕部署。

---

## 三、如何將本案例庫融入你的開課與企業內訓？

1. **公開招生課（跨產業工程師）**：主線使用原本的通用案例（《阿琴的四十五分鐘》＋官方範例），每單元最後 20 分鐘帶學員看本庫的半導體對照架構，大幅提升竹科／南科／內科工程師的轉化率。
2. **半導體企業內訓包班**：
   - 若客戶是 **晶圓廠／封測廠（製程、品保、資材部門）**：直接主推 **[課程 7：半導體製造 AI Agent 實戰](07-semiconductor-process-8d-supplychain.md)**（8D 報告＋製程老師傅＋供應鏈調撥）。
   - 若客戶是 **IC 設計／封測／材料設備商（FAE、業務、文管、IT 部門）**：直接主推 **[課程 8：半導體技術材料知識庫與 Email/Slack/Teams 客規問答系統](08-semiconductor-kb-omnichannel-spec-qa.md)**。
   - 若客戶要建 **跨部門 AI 平台團隊（36–72 小時長期培訓）**：以課程 1–6 為技術骨幹，將每一門課的期末專題全面切換為上述 S1–S8 半導體情境！

---

## 四、8 份可直接離線執行的半導體實作 Notebook（`Semi01`–`Semi08`）

以下 8 份 Jupyter Notebook 皆已內建**完整去識別化合成樣本資料**，並於專案鎖定環境（`LangChain 1.7.0` / `LangGraph 1.3.5` / `Deep Agents 0.7.53` / `FastMCP 4.2.10`）逐格通過 Jupyter Kernel 實測：

| 情境 | 實作 Notebook | 內建合成樣本與核心驗收 |
|---|---|---|
| **S1** | [`Semi01_supply_chain_dispatch.ipynb`](../notebooks/Semi01_supply_chain_dispatch.ipynb) | 三座記憶體內 FastMCP 倉庫（bottle/gallon 換算、IQC 扣留、在途、逾時）＋ BOM 停線展開＋車規替代料防呆＋ERP 斷線重連不重複建單 |
| **S2** | [`Semi02_8d_report_workflow.ipynb`](../notebooks/Semi02_8d_report_workflow.ipynb) | MES/SPC/FDC/FA 切片資料＋跨天 `SqliteSaver`＋雙 RMA 反序 Hold Lot HITL＋Prover-Verifier 5-Why Subgraph＋`RubricMiddleware` 攔截敷衍對策 |
| **S3** | [`Semi03_tech_material_kb.ipynb`](../notebooks/Semi03_tech_material_kb.ipynb) | 9 份 MSDS/COA/多版 Spec/NDA/埋雷 SOP＋表格保真 SQLite＋跨日期版本切換＋NDA 防火牆＋`llm-wiki lint` 揪出矛盾與過期引用 |
| **S4** | [`Semi04_process_veteran_copilot.ipynb`](../notebooks/Semi04_process_veteran_copilot.ipynb) | 12 批異常／對照晶圓＋`Store` 機台體質記憶＋`Send` 4 路平行共因濃縮比＋`SKILL.md` Gen-3/Gen-4 反例切換＋Golden Recipe 唯讀硬攔截 |
| **S5** | [`Semi05_omnichannel_spec_qa.ipynb`](../notebooks/Semi05_omnichannel_spec_qa.ipynb) | Email/Slack/Teams 5 則事件＋`message_id` 去重＋租戶 NDA 鎖定＋FastMCP PLM ＋唯讀 ERP＋三級風險路由與 FAE 審核卡 |
| **S6** | [`Semi06_pcn_ecn_impact.ipynb`](../notebooks/Semi06_pcn_ecn_impact.ipynb) | 5 家跨產業合約＋`Send` 三部門評估＋通知期紅燈違約預警＋LTB 冷鏈超儲與 6 個月效期雙警報＋英／日／中三語客戶草稿＋ECN 簽核 |
| **S7** | [`Semi07_yield_coding_agent.ipynb`](../notebooks/Semi07_yield_coding_agent.ipynb) | 197 顆圓形晶圓合成 CSV（含 ASCII Wafer Map 熱力圖）＋AST 零執行外連防洩密審查＋隔離沙盒 TDD＋Ralph `progress.md`＋Diff Approval |
| **S8** | [`Semi08_pip_security_eval_deploy.ipynb`](../notebooks/Semi08_pip_security_eval_deploy.ipynb) | 8 題紅隊攻擊集＋Train/Holdout 12 題 `better-harness` 決策（抓出 Overfit 作弊版）＋Air-Gapped 地端 vLLM 政策檢查＋12 項 Go-Live 稽核表 |
