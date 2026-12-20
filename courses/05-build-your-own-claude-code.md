# 課程 5｜從零打造你的 Claude Code：自主 Coding Agent 與自動 PR 審查實戰（12 小時）

> **副標**：不只會用 Claude Code 下提示，更要親手造出屬於自己的終端 Coding Agent——掌握 Plan → Implement → Verify → Deliver 迴圈、AST 精準 PR 審查、Sandbox 安全隔離、Approval 關卡與 Ralph 長任務模式。

---

## 一、課程基本資訊

- **總時數**：12 小時（4 個單元 × 3 小時）
- **目標學員**：全端／後端工程師、技術主管（Tech Lead）、想為團隊客製專屬開發代理或自動 PR Review 流程的開發者
- **先修要求**：熟悉 Python、Git、基本命令列操作與單元測試（`pytest`）；建議先看過課程 1 或課程 4 基礎概念
- **開課熱度與定位**：**全系列流量與變現王牌課**，切中 2026 軟體工程師最狂熱的 Coding Agents / Claude Code / 規格驅動開發（SDD）主題，直接呼應全書壓軸 Ch43–44
- **核心環境**：Python 3.12 + `uv sync --locked`（LangGraph 1.3.5 / Deep Agents 0.7.53 + 本地安全測試 Repo）

---

## 二、學完這門課，學員能帶走什麼？

1. **徹底搞懂 Claude Code / Open SWE 背後的工程設計**：知道頂級 Coding Agent 如何用 `glob`/`grep`/精準 diff 節省 Context，以及為何「能跑測試自我驗證」是自主編碼的成敗分水嶺。
2. **帶走一套低噪音、不執行惡意程式的 PR 審查 Agent**：使用 Python AST 靜態分析比對 diff，只回報本次 PR 新增的問題，不再洗版舊程式碼。
3. **親手做出一個能跑在終端機的 Mini Claude Code**：具備任務規劃（`write_todos`）、讀寫檔案、執行 `pytest` 驗證與修錯、危險指令 HITL Approval、專案 `AGENTS.md` / `SKILL.md` 掛載，以及克服長任務失憶的 Ralph 迴圈。

---

## 三、對應 Repo 現有素材（就緒度 65%）

| 類型 | 素材檔案 | 本課用途 |
|---|---|---|
| **實戰 Lab** | [`Lab11_pr_review.ipynb`](../notebooks/Lab11_pr_review.ipynb) | Unit 2 Python AST 精準 PR 程式碼審查（只報新增問題） |
| **官方導讀** | [`03-deploy-coding-agent.md`](../deepagents-examples-guide/03-deploy-coding-agent.md) | Unit 1 Plan→Implement→Review→Deliver 與宣告式 `AGENTS.md` 拆解 |
| **官方導讀** | [`11-ralph_mode.md`](../deepagents-examples-guide/11-ralph_mode.md) | Unit 3 Ralph 自主迴圈（每輪 Fresh Context＋Git／檔案系統當記憶） |
| **官方導讀** | [`12-rlm_agent.md`](../deepagents-examples-guide/12-rlm_agent.md) | Unit 4 遞迴 REPL 與批次扇出進階架構 |
| **官方導讀** | [`13-repl_swarm.md`](../deepagents-examples-guide/13-repl_swarm.md) | Unit 4 程式化平行派工 Swarm 思維 |
| **生態依據** | [`trend-research/README.md`](../trend-research/README.md) | Unit 1 & 2 參考 `langchain-ai/open-swe`（單月 1,100+ commits 活躍趨勢） |
| **壓軸藍圖** | `README.md` Ch43–44 設計 | Unit 1–4 終端 Coding Agent（對應 `dcode`）架構主軸 |

---

## 四、12 小時逐小時課程規劃

### Unit 1（Hour 1–3）｜Coding Agent 核心架構：探索程式碼庫與規劃（Plan）

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 1** | **為什麼 Coding Agent 比一般聊天機器人難十倍？**<br>・拆解 Claude Code、Open SWE 與官方 `deploy-coding-agent` 的四階段核心：`Plan → Implement → Review → Deliver`<br>・宣告式開發體驗：剖析 `AGENTS.md`、`agent.json` 與 `skills/planning/SKILL.md` 的職責分工 | `03-deploy-coding-agent.md` |
| **Hour 2** | **程式碼庫探索工具設計與 Context 節流**<br>・為什麼絕不能把整個 Repo 檔案全讀進 Context？<br>・設計專為程式碼最佳化的唯讀工具：`glob_files`、`grep_search`、`read_file_range`（行號視窗讀取）與結構化 `write_todos` | Mini Coding Agent — Checkpoint A |
| **Hour 3** | **實作：打造你的 Coding Agent 第一版（唯讀探索＋規格拆解器）**<br>・在本地範例 Python 專案上啟動終端 CLI Agent<br>・輸入一句功能需求，驗證 Agent 自主搜尋相關檔案、釐清模糊需求、產出可執行的逐步修改計畫（Todo List） | 動手實作 Checkpoint A（CLI） |

- **Unit 1 驗收標準**：終端 Agent 能在不讀取無關檔案的前提下，精準定位目標函式與測試檔，產出含風險評估的結構化修改計畫。

---

### Unit 2（Hour 4–6）｜精準自動化 PR 審查：AST 靜態分析與零執行風險

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 4** | **為什麼團隊很快就把「AI PR 審查機器人」關掉？**<br>・兩大實務痛點：(1) 一直回報舊程式碼既有的陳年問題造成噪音疲勞；(2) 直接執行外部 PR 程式碼導致 CI/CD 被植入惡意指令<br>・參考 `open-swe` 與 `skills/code-review/lint_check.py` 的靜態檢查策略 | `03-deploy-coding-agent.md`<br>`Lab11_pr_review.ipynb` 前半 |
| **Hour 5** | **用 Python AST 語法樹做差異化靜態檢查**<br>・解析修改前後的 AST 節點，過濾既有問題、鎖定本次 diff 新引入的風險模式<br>・將確定性靜態掃描結果交給 Agent 轉化為精準、具行號與修正建議的審查意見 | `Lab11_pr_review.ipynb` |
| **Hour 6** | **實作：低噪音 PR 程式碼審查 Agent（Lab 11）**<br>・完成 Lab 11：在不執行任何外來程式碼的前提下，精準回報本次 PR 新增的兩類問題，對既有問題保持靜默<br>・延伸練習：新增一條團隊專屬靜態規則（例如禁止在非同步函式內使用阻塞型 `time.sleep`），驗證自動抓出 | **實作**：`Lab11_pr_review.ipynb` |

- **Unit 2 驗收標準**：Lab 11 精準通過「不執行外來程式」、「零誤報既有問題」、「100% 抓出新增缺陷」三項驗證。

---

### Unit 3（Hour 7–9）｜安全改碼、Sandbox 測試迴圈與 Approval 關卡

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 7** | **從「整檔重寫」到「精準 Patch」＋ 測試驅動修復迴圈（TDD Loop）**<br>・設計防呆 `edit_file`（比對唯一目標片段、失敗回報上下文而非靜默覆蓋）<br>・Implement → Run `pytest` → Read Traceback → Fix 的自主除錯迴圈與最大重試上限 | Mini Coding Agent — Checkpoint B |
| **Hour 8** | **安全防線：Sandbox 隔離與危險操作 HITL Approval**<br>・本地受限工作區 vs Docker / LangSmith Sandbox 隔離架構對比<br>・將動作分級：唯讀（自動放行）、改檔／跑測試（可視需要確認）、刪除／`git push`／網路請求（強制觸發 LangGraph `interrupt()` 人工核准） | `Ch11` HITL 模式整合<br>`03-deploy-coding-agent.md` |
| **Hour 9** | **長任務不失憶的秘訣：Ralph 模式（Fresh Context Loop）**<br>・逐段導讀 `11-ralph_mode.md`：為什麼讓單一對話連改 15 個檔案會越改越爛？<br>・每輪重開乾淨 Context，把「進度狀態」交給檔案系統（`progress.md` / `todos`）與 `git log` 接棒 | `11-ralph_mode.md`<br>動手實作 Checkpoint B（改碼＋跑測試＋Approval） |

- **Unit 3 驗收標準**：Agent 收到修 Bug 任務後，觸發編輯審核、經學員批准寫入檔案、自動跑 `pytest` 驗證綠燈；遇到未核准危險指令（如 `rm -rf`）確實中止攔截。

---

### Unit 4（Hour 10–12）｜專案 Skills、多檔案平行思維與期末終端 Coding Agent 驗收

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 10** | **為你的 Coding Agent 加上團隊靈魂：`AGENTS.md`、記憶與 Skills**<br>・撰寫高訊噪比的專案 `AGENTS.md`（架構約定、測試指令、禁止事項）<br>・掛載 `skills/coding-prefs/SKILL.md`（個人偏好記憶）與 `skills/code-review/SKILL.md`（交付前自檢清單） | `03-deploy-coding-agent.md`<br>Checkpoint C |
| **Hour 11** | **進階視野：大規模批次重構與平行 Coding Swarm**<br>・導讀 `12-rlm_agent.md`（遞迴 REPL + PTC 批次扇出）與 `13-repl_swarm.md`（把平行派工編排寫成腳本 skill）<br>・討論實務邊界：多檔案平行修改時的 Git worktree 隔離與合併衝突管理 | `12-rlm_agent.md`<br>`13-repl_swarm.md` |
| **Hour 12** | **期末實戰壓軸：端到端執行你的 Mini Claude Code**<br>・在指定的真實小型 Python 練習 Repo 上，交給你的終端 Coding Agent 一份規格書（Spec）<br>・全程驗收 4 階段：自主規劃 → 改碼並通過 `pytest` → 跑 Unit 2 的 AST PR Review 自檢 → 產生乾淨 Commit 摘要並經人工核准交付<br>・全班比較不同 `AGENTS.md` 與工具設計對成功率與 Token 消耗的影響 | 期末整合專案（Checkpoint C 端到端挑戰） |

- **Unit 4 驗收標準**：Mini Claude Code 成功在練習 Repo 完成指定功能與測試修復、通過靜態 PR 自檢，且全程保有完整 Approval 審計紀錄。

---

## 五、講師備課提醒與待補項目

- **既有素材涵蓋率 65%**，最難的 PR 審查實作（`Lab11`）與 4 篇深度導讀（`03`, `11`, `12`, `13`）均已完成，且與全書壓軸 Ch43–44 高度重合（備這門課＝同時推進完整版壓軸章節！）。
- **建議補強（約 2–3 天備課量）**：
  1. 在 `projects/mini_coding_agent/` 建立 3 個循序漸進的教學檢查點（Checkpoint A 唯讀探索、Checkpoint B 改碼＋測試＋Approval、Checkpoint C 掛載 `AGENTS.md` + `SKILL.md` + Ralph 迴圈），並附帶一個內含 3 個刻意設計小 Bug 的練習目標 Repo（`sample_repo/`），確保每位學員在課堂上都能穩定重現「改碼 → 紅燈 → 自動修錯 → 綠燈」的爽感。
  2. 提供腳本化離線 Mock 模型選項，方便學員在沒開 API Key 時也能先驗證 Approval 攔截與工具契約。

---

## 六、半導體業進階情境延伸（企業內訓／高複雜度案例替換指南）

晶圓廠與 IC 設計公司的 PIE / YE / TE（整合／良率／測試工程師）無法將機密測試資料貼到外部公有雲 AI 工具，因此在內網沙盒打造專屬 Coding Agent 是極高價值的應用（詳見 [`semiconductor-scenarios.md`](semiconductor-scenarios.md) 情境 S7）：

| 原課堂單元與基底 Lab | 半導體進階替換情境 | 增加的真實工程複雜度 |
|---|---|---|
| **Unit 1（探索與規劃）** | **內網良率與測試分析專案（STDF / Wafer Map / SPC）探索（S7）** | 掛載部門專屬 `AGENTS.md`，規範資料目錄結構、去識別化假資料位置與公司統一統計分析模組，避免 Agent 重複造輪子 |
| **Unit 2（`Lab11` AST PR 審查）** | **防資料外洩與高風險指令的靜態程式碼安檢（S7）** | 擴充 Python AST 審查規則：除只報新增問題外，強制攔截未經核准的外部網路呼叫（`requests`/`urllib`/`socket`）、硬編碼資料庫帳密與明文傾印敏感 Wafer 座標至公用 Log |
| **Unit 3（Sandbox + Approval）** | **先跑去識別化測試集驗證、核准後再進正式資料夾（S7）** | Coding Agent 僅能在隔離 Sandbox 內對合成假資料（Synthetic STDF/CSV）撰寫腳本並跑通 `pytest` 驗證繪圖與統計數值；通過後經工程師 Approval 才交付正式執行 |
| **Unit 4（Skills + 批次重構）** | **多廠區舊版良率腳本批次升級與標準化（S7）** | 掛載 `skills/stdf-analysis/SKILL.md` 與 Ralph Fresh-Context 迴圈，將數十支老舊單次分析腳本批次重構為可維護、附單元測試的標準化工具庫 |
