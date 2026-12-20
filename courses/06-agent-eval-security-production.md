# 課程 6｜AI Agent 生產上線全攻略：測試、Eval、資安防護與多租戶部署（12 小時）

> **副標**：跨越「Demo 很酷，但根本不敢上線」的鴻溝——建立可跑在 CI/CD 的離線測試套件、用 Eval 驅動自動優化 Harness、抵禦 Prompt Injection 與越權攻擊，最後打包為多租戶生產服務。

---

## 一、課程基本資訊

- **總時數**：12 小時（4 個單元 × 3 小時）
- **目標學員**：Tech Lead、資深後端／平台工程師、資安工程師、正準備將 AI Agent 系統交付至企業正式環境的專案團隊
- **先修要求**：具備 Agent 開發經驗（熟悉 LangGraph 或 Deep Agents 基礎）、懂基本 `pytest`、HTTP API 與 Docker 概念
- **開課熱度與定位**：**高單價 B2B 企業內訓與學程壓軸課**，直擊 2026 企業導入 Agent 最大卡關點——可測試性、品質評測（Eval）、資安合規與成本控管
- **核心環境**：Python 3.12 + `uv sync --locked`（LangGraph 1.3.5 / Deep Agents 0.7.53 / `pytest` / FastAPI / Docker）

---

## 二、學完這門課，學員能帶走什麼？

1. **建立「零 Token 費用、可進 CI」的分層測試金字塔**：告別每次改完 Prompt 就手動亂聊五句的「憑感覺開發」，學會用 Fake/Scripted Model 鎖死路由、工具呼叫與狀態遷移。
2. **落地 Eval-Driven Harness Engineering**：學會設計評測資料集（Train / Holdout）、結合程式碼斷言與 LLM-as-a-Judge / Rubric 評分，並看懂如何用外層 Agent 自動優化內層 Harness（`better-harness`）。
3. **完成企業級資安防禦與生產部署交付模板**：實戰演練越權查單、誘導寫入敏感路徑與 Prompt Injection 防護，並把 Agent 打包成支援 SSE 串流、多租戶隔離、Tracing 監控與健康檢查的容器服務。

---

## 三、對應 Repo 現有素材（就緒度 65%）

| 類型 | 素材檔案 | 本課用途 |
|---|---|---|
| **書稿教材** | [`Ch18_測試LangGraphAgent.md`](../manuscript/Ch18_測試LangGraphAgent.md) ＋ `README.md` Part IV 藍圖（Ch45–53） | Unit 1 分層測試與全課生產交付架構 |
| **章節 Notebook** | [`Ch18_測試LangGraphAgent.ipynb`](../notebooks/Ch18_測試LangGraphAgent.ipynb) | Unit 1 LangGraph 單元／整合測試實戰 |
| **防禦案例** | [`Lab02`](../notebooks/Lab02_order_tool.ipynb)、[`Lab04`](../notebooks/Lab04_report_permissions.ipynb)、[`Lab10`](../notebooks/Lab10_rubric_revision.ipynb)、[`Lab12`](../notebooks/Lab12_sales_analytics.ipynb) | Unit 3 權限隔離、檔案防護、SQL 越權與 Rubric 檢核 |
| **官方導讀** | [`15-better-harness.md`](../deepagents-examples-guide/15-better-harness.md) | Unit 2 Eval 驅動的 Harness 外層優化迴圈（Train/Holdout） |
| **官方導讀** | [`08-deploy-content-writer.md`](../deepagents-examples-guide/08-deploy-content-writer.md) | Unit 3 Per-user Memory + Supabase Auth 零程式碼多租戶隔離 |
| **官方導讀** | [`16-talon-whatsapp.md`](../deepagents-examples-guide/16-talon-whatsapp.md) | Unit 4 容器化 Runtime、通訊渠道（WhatsApp/Line 思路）與本機語音轉文字 |
| **自動化腳本** | [`scripts/check_notebooks.py`](../scripts/check_notebooks.py)、[`projects/book_assistant/test_ask.py`](../projects/book_assistant/test_ask.py) | Unit 1 離線 CI 自動化驗證實例 |

---

## 四、12 小時逐小時課程規劃

### Unit 1（Hour 1–3）｜告別憑感覺開發：非決定性 Agent 的分層測試金字塔

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 1** | **為什麼「測模型」不等於「測 Agent」？**<br>・你上線的不是裸模型，而是「模型＋Harness」整體系統<br>・Agent 測試四層金字塔：工具單元測試 → 節點與狀態遷移測試 → Scripted/Fake Model 軌跡（Trajectory）測試 → 端到端線上回歸 | `Ch18_測試LangGraphAgent.md` |
| **Hour 2** | **打造零 Token 費用、10 秒跑完的 CI 測試套件**<br>・用 Fake Chat Model 與確定性工具 Stub 鎖定條件分支、重試次數、Checkpointer 恢復與 `interrupt()` 行為<br>・參考本 repo `scripts/check_notebooks.py` 與 `projects/book_assistant/test_ask.py` 的工程紀律 | `Ch18_測試LangGraphAgent.ipynb`<br>`scripts/check_notebooks.py` |
| **Hour 3** | **實作：為一個多步驟 Agent 補齊 `pytest` 回歸測試**<br>・針對邊界情境撰寫自動化測試：空檢索結果、工具逾時、重複執行冪等性、超過最大步數停損<br>・設定 GitHub Actions CI 工作流，改壞路由或工具契約立即紅燈攔截 | `Ch18.ipynb` + `pytest` 實作練習 |

- **Unit 1 驗收標準**：學員完成一組不依賴外部 API Key 即可在 10 秒內跑完的 `pytest` 測試套件，涵蓋正常路徑與 3 種故障邊界。

---

### Unit 2（Hour 4–6）｜可觀測性（Tracing）與 Eval-Driven Harness 優化

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 4** | **Tracing、除錯與成本延遲分析**<br>・為什麼沒有 Trace 就無法在生產環境修 Agent Bug？<br>・LangSmith Tracing / OpenTelemetry 關鍵指標：單次任務 Token 成本、P95 延遲、工具失敗率、無窮迴圈偵測與告警閾值 | Part IV Tracing 與監控講義 |
| **Hour 5** | **設計科學化的 Agent Eval：程式碼斷言 × LLM-as-a-Judge × Holdout**<br>・如何拆分 **Train 集（給調優參考）** 與 **Holdout 集（防過度擬合 Prompt）**？<br>・三類 Evaluator 搭配：確定性規則檢查（Schema／引用／工具參數）、Rubric 檢核表、語意 LLM-as-a-Judge | `15-better-harness.md` 前半<br>`Lab10_rubric_revision.ipynb` |
| **Hour 6** | **深度導讀與實作：Eval 驅動的 Harness 自動優化迴圈（`better-harness`）**<br>・逐段拆解 `15-better-harness.md` 六步迴圈（Baseline → Proposer Workspace → Edit Surface → Train/Holdout Eval → 嚴格進步才保留 → Scorecard）<br>・實作簡化版 Eval Runner：針對 10 題測試集跑 Baseline、修改 Harness（Prompt 或 Tool 說明）、重新評分並自動產出對比報表 | `15-better-harness.md`<br>簡易 Eval Runner 實作（待補範本） |

- **Unit 2 驗收標準**：能產出一份含 Baseline vs Candidate 通過率、失敗案例分類與 Token 成本比較的自動化 Eval Scorecard。

---

### Unit 3（Hour 7–9）｜企業級資安防線、Guardrails 與多租戶隔離

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 7** | **AI Agent 專屬資安威脅地圖（OWASP LLM / Agentic 風險）**<br>・間接 Prompt Injection（藏在網頁、文件或資料庫欄位裡的惡意指令）、越權工具呼叫、敏感資料（PII）外洩與無限迴圈成本攻擊（Denial of Wallet）<br>・🩸 **黃金鐵則**：安全邊界必須由**程式碼／Runtime／權限系統**執行，永遠不可只靠 System Prompt 規勸模型 | 整合回顧 `Lab02`, `Lab04`, `Lab12` 防禦設計 |
| **Hour 8** | **多租戶認證與記憶隔離架構**<br>・逐段導讀 `08-deploy-content-writer.md`：Per-user Memory Namespace＋Supabase Auth 如何做到零跨租戶污染<br>・設計 Input/Output Guardrails Middleware（PII 遮罩、敏感指令阻斷、每使用者 Token 配額限制） | `08-deploy-content-writer.md` |
| **Hour 9** | **實作：Agent 紅隊攻防工作坊**<br>・使用預先準備的紅隊測試集對未設防 Agent 展開攻擊：(1) 誘導跨門市查單、(2) 路徑穿越竄改來源檔、(3) 藏在文件中的 Prompt Injection 誘導呼叫危險工具<br>・逐一掛上 Context 注入隔離、權限白名單與 Guardrails Middleware，重新跑紅隊測試達成 100% 攔截 | 紅隊攻防實作（待補紅隊測試集） |

- **Unit 3 驗收標準**：紅隊攻擊測試集在加固前可成功觸發漏洞、加固後 100% 被確定性攔截，且正常業務查詢不受誤傷。

---

### Unit 4（Hour 10–12）｜生產部署架構、即時串流 API 與技術選型總結

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 10** | **從 Notebook 到 Production API：部署架構選型**<br>・FastAPI + SSE（Server-Sent Events）封裝 LangGraph 串流與 HITL 中斷／恢復端點<br>・資料庫與狀態持久化升級：從 SQLite 遷移至 PostgreSQL Checkpointer / Store<br>・託管（LangGraph Platform）vs 自架（Docker + Agent Protocol）成本與資安合規權衡 | Part IV 部署與遷移講義 |
| **Hour 11** | **多渠道整合與框架選型決策（Deep Agents vs Claude Agent SDK）**<br>・逐段導讀 `16-talon-whatsapp.md`：容器化 Runtime 如何接軌即時通訊（WhatsApp / Line / Slack 設計模式）與本機語音轉文字<br>・企業架構師選型指南：LangGraph vs Deep Agents vs Claude Agent SDK vs OpenAI Agents SDK 怎麼選、如何避免供應商鎖定（Model Lock-in） | `16-talon-whatsapp.md`<br>Part IV Ch53 選型藍圖 |
| **Hour 12** | **期末交付壓軸：Production-Ready Agent 打包與上線檢核表（Go-Live Checklist）**<br>・將前面課程打造的核心 Agent 封裝為含 Dockerfile、FastAPI SSE、JWT/Header 租戶隔離、`/health` 檢查、CI 測試與 Eval 門檻的完整專案<br>・學員依「企業上線 12 項 Go-Live Checklist」交叉審查並完成最終 Demo | 期末部署範本（待補 FastAPI + Docker 骨架） |

- **Unit 4 驗收標準**：容器化服務可於本機成功啟動，通過 `/health`、串流提問、多租戶隔離驗證與 CI 離線回歸檢查。

---

## 五、講師備課提醒與待補項目

- **既有素材涵蓋率 65%**，`Ch18` 測試專章、4 個防禦型 Lab 與 3 篇高品質導讀（`08`, `15`, `16`）已奠定深厚內容基礎。
- **建議補強（約 2 天備課量）**：
  1. `projects/agent_production_kit/`（一次服務 Unit 2–4）：
     - `eval_runner.py` + 10 題離線 Train/Holdout 測試集（示範 Baseline vs Candidate Scorecard）
     - `red_team_tests.py`（3 類攻擊用例與對應防護 Middleware）
     - `app.py`（FastAPI SSE + Checkpointer + 租戶 Header 隔離）＋ `Dockerfile`
  2. 製作一份可帶回公司直接使用的 1 頁式 **《AI Agent 企業上線 12 項 Go-Live Checklist》**，作為企業內訓的超高價值贈品。

---

## 六、半導體業進階情境延伸（企業內訓／高複雜度案例替換指南）

半導體廠對 **PIP（機密智財保護）**、**無外網地端部署** 與 **多客戶 NDA 隔離** 的標準是全科技業最高等級，非常適合將本課升級為半導體企業上線專訓（詳見 [`semiconductor-scenarios.md`](semiconductor-scenarios.md) 情境 S5、S8）：

| 原課堂單元與基底素材 | 半導體進階替換情境 | 增加的真實工程複雜度 |
|---|---|---|
| **Unit 2（`better-harness` Eval）** | **8D 報告與客規問答量化上線門檻（S2 / S5 / S8）** | 設計半導體專屬 Eval Scorecard（拆 Train/Holdout）：要求 **NDA 洩密率 = 0%、規格數值引用正確率 ≥ 98%、高風險交期承諾誤發率 = 0%**，未達標禁止發布 |
| **Unit 3（紅隊攻防與多租戶隔離）** | **Email / Slack / Teams 客規系統 PIP 紅隊演練（S5 / S8）** | 實戰 4 種高仿真攻擊：(1) 客戶 B 假冒代理商套問客戶 A 客規、(2) 供應商 COA PDF 備註暗藏間接 Prompt Injection 企圖繞過 IQC、(3) 誘導引用廢止舊版 Spec、(4) 誘導越權改寫唯讀 Golden Recipe |
| **Unit 4（部署與通訊渠道整合）** | **斷網內網（Air-Gapped）地端模型部署＋多渠道串接（S5 / S8）** | 示範同一套 LangGraph / Deep Agents 服務在無外網廠區無縫切換至地端 **vLLM / Ollama / 企業私有雲**，並對接 **Email（Microsoft Graph/IMAP）、Slack Bolt 與 Microsoft Teams Bot** 的三級風險分流與 Shadow Mode（影子模式）漸進上線 |

> 完整 12 小時多渠道客規問答＋PIP 紅隊實戰，請參考 **[課程 8｜半導體技術材料知識庫與 Email / Slack / Teams 客規問答系統實戰](08-semiconductor-kb-omnichannel-spec-qa.md)**。
