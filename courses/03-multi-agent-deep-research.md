# 課程 3｜Multi-Agent 系統架構：平行派工、長期記憶與 Deep Research 實戰（12 小時）

> **副標**：擺脫「塞一大堆 Prompt 給單一 Agent」的瓶頸——學會正確拆解 Subgraphs、用 `Send` 平行扇出調查、以 Store 建置長期記憶，親手打造帶引用的 Deep Research 多代理系統。

---

## 一、課程基本資訊

- **總時數**：12 小時（4 個單元 × 3 小時）
- **目標學員**：已寫過單一 Agent，準備建構跨步驟研究、競品分析、內容協作或複雜多部門任務系統的中階開發者
- **先修要求**：熟 Python、了解 LangGraph 基本 State / Node / Edge 運作（建議先完成課程 1）
- **開課熱度與定位**：**2026 進階架構熱門課**，解決「單一 Agent 上下文爆炸、長流程品質飄移」的核心痛點
- **核心環境**：Python 3.12 + `uv sync --locked`（LangGraph 1.3.5 / Deep Agents 0.7.53）

---

## 二、學完這門課，學員能帶走什麼？

1. **建立架構判斷力（Workflows vs Agents）**：不再為了用 Multi-Agent 而硬拆，能清楚判斷該用確定性 Workflow、Subgraph 還是自主 Orchestrator-Worker。
2. **精通動態平行扇出與髒資料核對**：能用 LangGraph `Send` API 同時分派多個調查子任務，並正確處理來源重複、缺漏、封存專案與彼此矛盾的資料。
3. **實作一套 Deep Research 多代理系統**：具備「任務拆解 → 平行研究子代理 → `think_tool` 強制反思 → 跨對話長期記憶 → 帶引用與衝突標註的最終報告」。

---

## 三、對應 Repo 現有素材（就緒度 80%）

| 類型 | 素材檔案 | 本課用途 |
|---|---|---|
| **書稿教材** | [`Ch06_State設計.md`](../manuscript/Ch06_State設計.md)、[`Ch12_Subgraphs與模組化.md`](../manuscript/Ch12_Subgraphs與模組化.md) | Unit 1 Subgraphs 與 State 隔離契約 |
| **書稿教材** | [`Ch14_長期記憶與跨對話store.md`](../manuscript/Ch14_長期記憶與跨對話store.md)、[`Ch15_WorkflowsVsAgents編排模式.md`](../manuscript/Ch15_WorkflowsVsAgents編排模式.md) | Unit 1 & Unit 3 編排模式與長期記憶 Store |
| **實戰 Lab** | [`Lab08_research_brief.ipynb`](../notebooks/Lab08_research_brief.ipynb) | Unit 2 `Send` 平行研究簡報與 GitHub 快照核對 |
| **實戰 Lab** | [`Lab09_editorial_skills.ipynb`](../notebooks/Lab09_editorial_skills.ipynb) | Unit 3 子代理任務委派與術語表校對 |
| **官方導讀** | [`01-deep_research.md`](../deepagents-examples-guide/01-deep_research.md) | Unit 4 Deep Research 逐段原始碼拆解 |
| **官方導讀** | [`09-deploy-gtm-agent.md`](../deepagents-examples-guide/09-deploy-gtm-agent.md) | Unit 4 同步／非同步子代理策略協作案例 |
| **官方導讀** | [`10-async-subagent-server.md`](../deepagents-examples-guide/10-async-subagent-server.md) | Unit 4 Agent Protocol 非同步子代理伺服器架構 |

---

## 四、12 小時逐小時課程規劃

### Unit 1（Hour 1–3）｜編排模式選型：Workflows vs Agents 與 Subgraphs 模組化

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 1** | **什麼時候不該用 Multi-Agent？五大經典編排模式**<br>・對照 Anthropic / LangGraph 五大模式：Prompt Chaining、Routing、Parallelization、Orchestrator-Worker、Evaluator-Optimizer<br>・⏱ 三秒判斷：成本、延遲、可控性與失敗半徑評估表 | `Ch15_WorkflowsVsAgents編排模式.md`<br>`Ch15.ipynb` |
| **Hour 2** | **Subgraphs 與模組化邊界設計**<br>・共享 Schema Subgraph vs 私有 Schema Subgraph（透過包裝節點做輸入／輸出轉換）<br>・為什麼「把子代理的內部對話細節關在 Subgraph 裡」能大幅節省 Token 並減少幻覺？ | `Ch12_Subgraphs與模組化.md`<br>`Ch12.ipynb` |
| **Hour 3** | **實作：將單體流程重構為雙層 Subgraph 系統**<br>・把一個多步驟流程拆成「資料蒐集子圖」與「品質複核子圖」，設定獨立私有 State 與乾淨回傳契約<br>・驗證父圖與子圖的 Checkpointer 整合行為 | `Ch12.ipynb` 實作延伸 |

- **Unit 1 驗收標準**：完成一個父圖呼叫兩個私有 Schema 子圖的範例，能清楚展示子圖內部草稿不會污染父圖主對話歷史。

---

### Unit 2（Hour 4–6）｜動態平行派工（`Send`）與矛盾資料核對

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 4** | **Map-Reduce 與 LangGraph `Send` API 實戰**<br>・靜態平行邊 vs 執行期動態扇出（`Send(node_name, payload)`）<br>・匯聚（Fan-in）陷阱：如何寫出冪等、順序無關（Order-independent）的 Reducer？ | `Ch06_State設計.md`<br>`Ch15.ipynb` |
| **Hour 5** | **真實世界研究任務的四大髒資料地雷**<br>・《阿琴的四十五分鐘》第 8 回破題：「只看 GitHub 破萬顆星選教材，結果選到兩個已封存專案！」<br>・處理逆序回傳、重複資料、來源缺失與互相矛盾證據的資料模型設計 | `STORY.md` 第 8 回<br>`trend-research/README.md` |
| **Hour 6** | **實作：平行研究簡報系統（GitHub 真實維護訊號核對）**<br>・完成 Lab 08：使用 `Send` 平行檢核多個專案快照，針對逆序、重複、缺資料、矛盾四種邊界全部通過斷言<br>・挑戰題：加入第 9 個新專案資料並故意注入矛盾提交數，驗證報告自動標註警告 | **實作**：`Lab08_research_brief.ipynb` |

- **Unit 2 驗收標準**：Lab 08 在亂序平行回傳下仍產出一致、可重複的核對簡報，且正確標記已封存與矛盾項目。

---

### Unit 3（Hour 7–9）｜跨對話長期記憶（Store）與子代理委派隔離

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 7** | **短期記憶 vs 長期記憶：LangGraph `Store` 深入解析**<br>・Checkpointer（單一對話執行緒）vs Store（跨執行緒、跨天、跨專案記憶）<br>・三種記憶型態設計：語意記憶（使用者偏好／術語）、情節記憶（過往成功範例）、程序記憶（規則更新）<br>・Namespace 設計（`(org_id, user_id, "preferences")`）與語意搜尋 | `Ch14_長期記憶與跨對話store.md`<br>`Ch14.ipynb` |
| **Hour 8** | **從 Subgraph 到 Deep Agents 子代理委派（`task()`）**<br>・比較手刻 LangGraph Supervisor 與 Deep Agents 內建 `task()` 子代理委派的差異<br>・Context 隔離原則：主控只傳精簡任務包，子代理只回結構化結論 | `Lab09_editorial_skills.ipynb` 前半 |
| **Hour 9** | **實作：跨工作階段術語校對子代理**<br>・完成 Lab 09：透過 `task()` 委派校對子代理讀取 `SKILL.md` 術語表<br>・整合 Store：將團隊偏好的譯名與風格決策寫入長期記憶，在下一個新 `thread_id` 自動生效 | **實作**：`Lab09_editorial_skills.ipynb` + Store 延伸 |

- **Unit 3 驗收標準**：替換術語表後子代理即時產出正確譯名，且跨 `thread_id` 能從 Store 讀出先前儲存的團隊偏好。

---

### Unit 4（Hour 10–12）｜Deep Research 原始碼剖析與期末多代理實戰

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 10** | **逐段拆解官方 `deep_research` 生產架構**<br>・Orchestrator（`write_todos` + `task()` + 虛擬檔案系統 `.md` 產物）與 Research Subagents（上限 3 並行）<br>・為什麼要設計 `think_tool` 強制反思？為什麼繞開搜尋摘要（snippet）改抓全文 Markdown？<br>・如何用 Prompt 與最大呼叫次數控制研究預算，避免燒乾 API 費用 | `01-deep_research.md` |
| **Hour 11** | **進階延伸：同步 vs 非同步子代理服務架構**<br>・當研究任務要跑 10 分鐘怎麼辦？拆解 `deploy-gtm-agent` 與 `async-subagent-server`（Agent Protocol + Supervisor REPL）<br>・設計非同步任務狀態追蹤、進度輪詢與失敗重派策略 | `09-deploy-gtm-agent.md`<br>`10-async-subagent-server.md` |
| **Hour 12** | **期末專題實戰：打造你的專屬 Deep Research Agent**<br>・組裝完整系統：輸入研究主題 → 寫入 `research_request.md` → 平行派工 2–3 個研究子代理（離線用模擬資料集／線上接搜尋 API）→ 經 `think_tool` 檢查資料覆蓋度與矛盾 → 輸出帶引用編號的 `final_report.md`<br>・學員分組 Demo 報告品質與引用查核結果 | 期末整合專題（離線／線上雙軌骨架） |

- **Unit 4 驗收標準**：產出的 `final_report.md` 必須同時滿足「每個論點具可追溯引用編號」、「對矛盾來源明示分歧」、「嚴格遵守最大子代理並行與研究輪數上限」。

---

## 五、講師備課提醒與待補項目

- **既有素材涵蓋率 80%**，核心觀念章節（Ch06, 12, 14, 15）、兩個強大 Lab（08, 09）與三篇逐段導讀（01, 09, 10）均已到位。
- **建議補強（約 1 天備課量）**：
  1. 建立 1 份 Unit 4 專用的 `projects/mini_deep_research/` 期末骨架（預設掛載本地模擬網頁／文件集，無需 `TAVILY_API_KEY` 也能在課堂離線驗證完整 Orchestrator → Subagent → `think_tool` → `final_report.md` 流程；填入 API Key 即可切換即時連網研究）。

---

## 六、半導體業進階情境延伸（企業內訓／高複雜度案例替換指南）

半導體製造與供應鏈極度依賴跨系統、多面向同步排查，本課的 Subgraphs、`Send` 平行派工與長期記憶 `Store` 可直接升級為以下複雜案例（詳見 [`semiconductor-scenarios.md`](semiconductor-scenarios.md)）：

| 原課堂單元與基底 Lab | 半導體進階替換情境 | 增加的真實工程複雜度 |
|---|---|---|
| **Unit 1（Subgraphs 模組化）** | **8D 報告 D4 根因分析 Prover-Verifier 雙代理子圖（S2）** | 將「提出 5-Why 假設並查證 MES/SPC/FMEA」的 Prover 與「專職挑漏洞、追問流出原因」的 Verifier 封裝於獨立 Subgraph，避免反覆辯論草稿污染主流程 Context |
| **Unit 2（`Lab08` `Send` 平行核對）** | **跨廠／跨腔體 Commonality 共因平行調查（S4）** | Wafer Map 出現 Edge Ring 或良率波動時，平行扇出 4 路子代理（機台 PM 履歷、前 3 站路徑、材料/特氣 Batch、歷史戰情紀錄），處理量測缺漏與矛盾數據 |
| **Unit 3（`Ch14` Store + `Lab09`）** | **製程老師傅機台體質長期記憶（S4）** | 以 `(fab_id, tool_id, chamber_id)` 為 Store Namespace，跨天累積特定機台（如 `ETCH-04-CHB`）的調參經驗、保養週期脾氣與曾失敗的反例教訓 |
| **Unit 4（Deep Research 專題）** | **上游供應商 PCN / ECN 工程變更跨部門衝擊評估（S6）** | 平行委派「BOM 影響展開」、「車規 AEC-Q100 合約通知期核對（紅燈預警）」、「最後備料 LTB 計算」三大子代理，產出帶引用證據的衝擊評估報告 |

> 完整 12 小時半導體現場案例拆解，見 **[課程 7](07-semiconductor-process-8d-supplychain.md)** 與 **[課程 8](08-semiconductor-kb-omnichannel-spec-qa.md)**。
