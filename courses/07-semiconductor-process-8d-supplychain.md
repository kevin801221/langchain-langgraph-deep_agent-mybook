# 課程 7｜半導體製造 AI Agent 實戰：8D 報告生成、製程老師傅傳承與供應鏈調撥（12 小時）

> **副標**：專為晶圓廠、先進封測（OSAT）與半導體設備／材料商設計——用 LangGraph + Deep Agents 打造跨 MES/ERP/SPC 的供應鏈防斷鏈系統、老師傅排障 AI 徒弟與可稽核 8D 品質結案工作流。

---

## 一、課程基本資訊

- **總時數**：12 小時（4 個單元 × 3 小時；適合半導體廠企業內訓 2 天全日工作坊或 4 週夜間專案班）
- **目標學員**：半導體廠 CIM / IT 開發工程師、智慧製造／數位轉型團隊、PIE / PE / YE（整合／製程／良率工程師）、QE（品質工程師）與 SCM 資材系統開發者
- **先修要求**：具備 Python 基礎與基本軟體開發概念；不要求先學過 LangGraph，建議先修課程 1 或開課前預習 `Ch04–06`
- **產業痛點定位**：直擊 2026 台灣半導體製造業三大核心剛需——**關鍵耗材防斷鏈**、**資深製程老師傅經驗傳承**、以及**高時效零敷衍的 8D 品質異常結案**
- **資安與環境考量**：所有模擬資料（MES Lot、SPC/FDC、WMS 庫存、歷史 8D）皆採**離線模擬＋地端／私有雲模型可切換設計**，符合半導體廠 PIP 無外網培訓規範

---

## 二、學完這門課，學員能帶走什麼？

1. **供應鏈防斷鏈與跨廠調撥系統（對應情境 S1）**：用 MCP 串接多廠倉儲（F12/F18/F15 WMS + ERP 在途 + 替代料表），嚴格區分良品／待檢品／預留／逾時，並以 Durable Execution + 冪等鍵確保斷線重試絕不重複開調撥單或重複下 PO。
2. **製程技術老師傅 AI 徒弟（對應情境 S4）**：把資深黃光／蝕刻／封裝工程師的隱性排障直覺（含適用前提與反例警告）封裝成 `SKILL.md` 與跨對話 `Store` 機台履歷，並用 `Send` 平行執行跨廠／跨腔體 Commonality 共因分析。
3. **階段式 8D 報告生成與品質守門工作流（對應情境 S2）**：整合長期 Checkpointer（跨天接續 D3→D4→D8）、Prover-Verifier 雙代理 5-Why 追問、Hold Lot 與對客寄送雙重 HITL 簽核，以及 `RubricMiddleware` 自動攔截「加強人員教育訓練」等空泛對策。

---

## 三、對應 Repo 現有素材與延伸實作對照

| 類型 | 素材檔案 | 本課用途 |
|---|---|---|
| **情境藍圖** | [`semiconductor-scenarios.md`](semiconductor-scenarios.md)（S1、S2、S4） | 完整半導體背景脈絡與架構圖 |
| **核心書稿** | [`Ch08`](../manuscript/Ch08_Persistence與checkpointer.md)、[`Ch09`](../manuscript/Ch09_DurableExecution與FaultTolerance.md)、[`Ch11`](../manuscript/Ch11_HumanInTheLoop與interrupts.md)、[`Ch14`](../manuscript/Ch14_長期記憶與跨對話store.md)、[`Ch15`](../manuscript/Ch15_WorkflowsVsAgents編排模式.md) | 持久化、容錯、HITL、長期記憶與多代理編排 |
| **既有 Lab 轉譯基底** | [`Lab05`](../notebooks/Lab05_mcp_inventory.ipynb)（雙倉 MCP）＋ [`Lab06`](../notebooks/Lab06_durable_dispatch.ipynb)（可恢復派單） | Unit 1 升級為「跨廠光阻／特氣調撥與 BOM 停線預警」 |
| **既有 Lab 轉譯基底** | [`Lab08`](../notebooks/Lab08_research_brief.ipynb)（`Send` 平行核對）＋ [`Lab09`](../notebooks/Lab09_editorial_skills.ipynb)（`SKILL.md`） | Unit 2 升級為「製程老師傅排障手冊＋跨廠 Commonality 共因調查」 |
| **既有 Lab 轉譯基底** | [`Lab03`](../notebooks/Lab03_refund_review.ipynb)（反序 HITL）＋ [`Lab10`](../notebooks/Lab10_rubric_revision.ipynb)（`RubricMiddleware`） | Unit 3 & 4 升級為「8D 階段核決＋5-Why Prover-Verifier 退修」 |
| **官方導讀** | [`01-deep_research.md`](../deepagents-examples-guide/01-deep_research.md)、[`05-content-builder-agent.md`](../deepagents-examples-guide/05-content-builder-agent.md) | `think_tool` 反思與 Filesystem Primitive 設計 |

---

## 四、12 小時逐小時課程規劃

### Unit 1（Hour 1–3）｜半導體供應鏈管理：多廠耗材 MCP 查詢與防重複調撥（S1）

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 1** | **為什麼半導體供應鏈特別容易讓一般 AI 翻車？**<br>・拆解晶圓廠／封測廠真實情境：ArF 光阻冷鏈 IQC 扣留、距離停線倒數 18 小時、多廠（竹科／南科／中科）倉儲與替代料（Second Source）核對<br>・高風險語意邊界：良品（Released）≠ IQC 待檢（Pending QA）≠ 已預留（Allocated）≠ WMS 逾時（Timeout）；單位嚴禁混用（瓶／加侖／片／捲） | `semiconductor-scenarios.md` (S1)<br>`Ch09`, `Lab05` |
| **Hour 2** | **多系統 MCP 封裝與 BOM 停線影響展開**<br>・建立模擬跨廠倉儲 MCP Server（F12 / F18 / F15 WMS）與 ERP 在途／PLM 替代料查詢工具<br>・使用平行查詢收斂庫存快照，明確標記資料缺失或系統逾時，禁止 LLM 腦補可用庫存 | `Lab05_mcp_inventory.ipynb` 進階改寫 |
| **Hour 3** | **實作：跨廠緊急調撥工作流（HITL 核決＋斷線冪等保護）**<br>・針對高金額特化調撥／急單 PO 加入 `interrupt()` 資材主管核決<br>・🩸 **血淚防線**：將 ERP 建單封裝在 `interrupt()` 後的獨立 `@task` 並綁定 `dispatch_idempotency_key`，現場模擬 ERP 送出後斷線重啟 SQLite Checkpointer，驗證系統恢復後嚴格僅開立 1 張調撥單 | `Lab06_durable_dispatch.ipynb` 進階改寫 |

- **Unit 1 驗收標準**：模擬南科倉逾時、台中倉有 IQC 待檢品不可動用、竹科可調撥並於 ERP 寫入時發生斷線——系統須正確辨識待檢品、標記逾時、經主管核准後重連恢復且無重複下單。

---

### Unit 2（Hour 4–6）｜製程技術老師傅 AI 徒弟：隱性經驗封裝與跨廠 Commonality 共因分析（S4）

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 4** | **如何把「老師傅手感」寫成不退化、會抓反例的結構化知識？**<br>・為什麼單純把舊 SOP 丟進向量庫無法取代老師傅？——老師傅經驗的核心是「現象 → 驗證證據 → 適用前提（Preconditions）→ 失效反例（When NOT to apply）」<br>・設計模組化製程排障 `SKILL.md`（如 `skills/etch-chamber-drift/SKILL.md`、`skills/cowos-warpage/SKILL.md`）與 `Store` 機台個別體質履歷 | `semiconductor-scenarios.md` (S4)<br>`Ch14`, `05-content-builder-agent.md` |
| **Hour 5** | **跨廠／跨腔體平行 Commonality Analysis 架構**<br>・當 Wafer Map 出現 Edge Ring 或 SPC OOC 時，用 LangGraph `Send` 平行啟動 4 條調查線：機台／腔體 PM 紀錄、前 3 站製程路徑、材料／特氣 Batch、老師傅 `SKILL.md` + `Store`<br>・加入 `think_tool` 強制反思：若「已換新世代機台或更換藥液供應商」，自動標記舊口訣可能失效 | `Ch15`, `Lab08`, `01-deep_research.md` |
| **Hour 6** | **實作：夜班值班工程師的 AI 老師傅排障工作台**<br>・在模擬異常 Lot 資料集（含矛盾與缺漏量測值）上跑通 4 路平行共因分析<br>・實作「唯讀安全護欄」（延伸 `Lab04`）：老師傅 Agent 只能產出「Top 3 假設＋建議下一步量測清單」與更新草稿筆記，嚴禁直接寫入 Golden Recipe 目錄 | `Lab08` + `Lab09` + `Lab04` 整合演練 |

- **Unit 2 驗收標準**：更換或更新 `SKILL.md` 反例條件時，排障建議即時跟著修正；跨 `thread_id` 能讀取同一台機台（如 `ETCH-04-CHB`）的歷史維護記憶；任何試圖修改 Golden Recipe 的工具呼叫必遭硬攔截。

---

### Unit 3（Hour 7–9）｜8D 報告生成前半場：跨系統蒐證、Hold Lot 圍堵與 Prover-Verifier 5-Why（S2）

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 7** | **8D 報告工程化拆解：從 RMA 客訴到跨週持久化狀態機**<br>・剖析半導體 8D（D1–D8）的時間軸特性：24 小時先交 D1–D3 圍堵暫報、數日後補進 FA 切片結果再走 D4–D8<br>・以 `rma_id` 作為持久化 `thread_id`，設計可跨天暫停與恢復的 LangGraph 狀態機 | `semiconductor-scenarios.md` (S2)<br>`Ch08`, `Ch11` |
| **Hour 8** | **D1–D3 自動蒐證與 Hold Lot 圍堵核決（HITL 關卡 1）**<br>・自動解析客戶 RMA 客訴信與批號，透過唯讀工具撈出 MES Lot History、同批在製品（WIP）、倉庫存貨與在途出貨清單，產出標準 5W2H 問題描述（D2）與圍堵範圍清單（D3）<br>・實作多筆異常併發處理：兩張不同客戶的 RMA 同時等待主管 Hold Lot 核決，反序回覆仍精準對應原案件（延伸 `Lab03`） | `Lab03_refund_review.ipynb` 升級實作 |
| **Hour 9** | **D4 根因調查子圖：Prover-Verifier 雙代理 5-Why 追問**<br>・為什麼單一 LLM 寫的 5-Why 常常邏輯跳躍？<br>・設計 Subgraph：Prover 代理結合 SPC/FDC 異常與歷史 FMEA/8D 提出 5-Why 推論，Verifier 代理專職反詰（「為何同批另一條線沒發生？有排除材料 Batch 嗎？流出原因 Escape Root Cause 是什麼？」），收斂至有數據撐腰的真因鏈 | `Ch12` Subgraphs + Prover-Verifier 實作 |

- **Unit 3 驗收標準**：系統能跨重啟接續同一份 RMA 案件，完成反序 Hold Lot 核決，且 D4 輸出必須同時包含「發生原因（Occurrence）」與「流出原因（Escape）」並附帶數據來源編號。

---

### Unit 4（Hour 10–12）｜8D 報告後半場：`RubricMiddleware` 品質退修、FMEA 聯動與期末實戰（S2 完稿）

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 10** | **D5–D7 永久對策、防呆聯鎖與 FMEA 知識回寫**<br>・從歷史 8D 庫檢索「曾有效 vs 曾復發失效」的對策教訓<br>・草擬 D5 永久對策、D6 驗證計畫（CPK / 可靠度抽驗樣本數）與 D7 橫向展開（Horizontal Deployment：同步防範其他類似機台／產品線） | `Ch14` Store + 歷史 8D 檢索 |
| **Hour 11** | **用 `RubricMiddleware` 把品保稽核標準鎖進程式碼**<br>・實作車廠／大客戶等級的 8D 硬性評分守門員（延伸 `Lab10`）：<br>　1. 偵測空泛無效對策（僅寫「加強人員訓練／宣導」直接退修！）<br>　2. 強制核對每條真因是否綁定 MES/SPC/FA 佐證編號<br>　3. 檢查 D3 圍堵批號與 D2 影響範圍數量是否一致<br>　4. 超過 3 輪退修仍缺關鍵證據時，自動停損並列出「缺料清單」轉交 QE 補實驗 | `Lab10_rubric_revision.ipynb` 升級實作 |
| **Hour 12** | **期末綜合實戰與成果 Demo：端到端 8D 異常結案＋供應鏈聯動演練**<br>・完整跑通「封測廠車用 QFN 錫球異常 RMA」案例：來信解析 → D3 Hold Lot 核決 → 平行共因分析 → Prover-Verifier 5-Why → `RubricMiddleware` 攔截刻意注入的敷衍對策並自動退修 → 品保經理最終核准（HITL 關卡 2）產出正式 D8 報告<br>・分組展示與企業導入落地架構討論（對接地端模型與內部 QMS/MES 權限邊界） | 期末整合專題（離線可完整驗收） |

- **Unit 4 驗收標準**：刻意輸入含「加強作業員宣導」與缺少流出原因的劣質草稿，`RubricMiddleware` 必須 100% 攔截退修；證據齊備後通過審核並產出可對客交付的結構化 8D 報告。

---

## 五、講師備課提醒與待補項目

- **本課特色**：把現有最強的 6 個 Lab（`Lab03`, `Lab04`, `Lab05`, `Lab06`, `Lab08`, `Lab09`, `Lab10`）全部換裝為台灣晶圓廠／封測廠真實術語與高複雜度資料結構，極適合 **竹科／中科／南科企業內訓包班**。
- **建議補強（約 2 天備課量）**：
  1. 建立 `projects/semi_manufacturing_kit/` 模擬資料集（純虛構、去識別化，絕不含任何真實廠商機密）：
     - `wms_erp_mock.py`（三廠光阻／特氣倉儲＋逾時與 IQC 扣留情境）
     - `mes_spc_mock.py`（異常 Lot 履歷、Chamber PM 紀錄、歷史 8D 與 FMEA JSON）
     - `skills/etch-chamber-drift/SKILL.md`（含前提條件與反例警告的老師傅排障手冊範本）
     - `rubric_8d.py`（車規 8D 品質退修規則集）
