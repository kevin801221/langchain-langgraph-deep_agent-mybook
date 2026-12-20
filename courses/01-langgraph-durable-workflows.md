# 課程 1｜LangGraph 實戰：打造可中斷、可恢復的企業級 AI Agent 工作流（12 小時）

> **副標**：從直線 Chain 升級到可控 Runtime——親手建構具身分隔離、人工審核（HITL）、狀態回溯與斷線不重複出單的企業級 Agent。

---

## 一、課程基本資訊

- **總時數**：12 小時（4 個單元 × 3 小時；可排為 2 天全日工作坊或 4 週晚間班）
- **目標學員**：會寫 Python（懂 type hints、基本 async 概念），用過 LLM API 或寫過簡單 Prompt／Chain，想把 Agent 真正送上線的軟體工程師
- **先修要求**：不需要先學過 LangGraph 或 Deep Agents
- **開課熱度與定位**：**全系列首發主力課**，對應 2026 台灣工程師詢問度最高的 Stateful Agent 核心地基
- **核心環境**：Python 3.12 + `uv sync --locked`（LangChain 1.7.0 / LangGraph 1.3.5），全程支援**離線可重現驗收**與 **Gemini 線上選做延伸**

---

## 二、學完這門課，學員能帶走什麼？

1. **建立三層架構心智模型**：分清 Framework（LangChain）、Runtime（LangGraph）與 Harness（Deep Agents）各自解決什麼問題，不再只當 API 調包俠。
2. **掌握 LangGraph 底層執行模型**：能自己畫出 State Schema、Reducer、Super-step 與 Conditional Edge，出錯時知道往哪裡除錯。
3. **實作一套生產級「門市客服與物流派單」工作流**：
   - 同訂單號在不同登入身分下嚴格隔離，不外洩他店資料
   - 支援多筆退款申請同時進入 Human-in-the-Loop（`interrupt`），即使反序核決也能精準回到原案件
   - 外部 API 送出後斷線重連，透過 SQLite Checkpointer 與冪等鍵恢復流程，確保**不會重複建單或重複扣款**

---

## 三、對應 Repo 現有素材（就緒度 95%）

| 類型 | 素材檔案 | 本課用途 |
|---|---|---|
| **故事導入** | [`STORY.md`](../STORY.md) | 序章＋第一、二幕情境（《阿琴的四十五分鐘》） |
| **書稿教材** | [`Ch01`](../manuscript/Ch01_為什麼需要agent框架.md)–[`Ch11`](../manuscript/Ch11_HumanInTheLoop與interrupts.md)、[`Ch13`](../manuscript/Ch13_FunctionalAPI.md) | 講義理論主體與「🩸 血淚教訓」踩坑整理 |
| **章節 Notebook** | `notebooks/Ch01`–`Ch11`, `Ch13` | 課堂 Live Coding 示範 |
| **實戰 Lab** | [`Lab01_simple_graph.ipynb`](../notebooks/Lab01_simple_graph.ipynb) | Unit 1 最小條件圖與邊界測試 |
| **實戰 Lab** | [`Lab02_order_tool.ipynb`](../notebooks/Lab02_order_tool.ipynb) | Unit 1 多店客服查單與身分隔離 |
| **實戰 Lab** | [`Lab03_refund_review.ipynb`](../notebooks/Lab03_refund_review.ipynb) | Unit 3 退款反序人工審核（HITL） |
| **實戰 Lab** | [`Lab06_durable_dispatch.ipynb`](../notebooks/Lab06_durable_dispatch.ipynb) | Unit 4 可恢復物流派單（期末整合） |

---

## 四、12 小時逐小時課程規劃

### Unit 1（Hour 1–3）｜從 Chain 到 Runtime：LangGraph 核心思維與 Graph API

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 1** | **為什麼需要 Agent Runtime？＋ 環境啟動**<br>・用《阿琴的四十五分鐘》序章破題：為什麼「把助理全部打開自動回」會出災難？<br>・Framework / Runtime / Harness 三層分層地圖<br>・用 `uv sync --locked` 啟動本課環境，確認離線與線上切換策略 | `STORY.md` 序章<br>`Ch01`, `Ch02`, `Ch03` |
| **Hour 2** | **用 LangGraph 思考：StateGraph、Node、Edge 與條件邊**<br>・`StateGraph` 建構、編譯與 `draw_ascii` / `draw_mermaid` 拓樸視覺化<br>・條件邊（Conditional Edge）路由與確定性邊界驗證<br>・實作：固定亂數種子驗證兩條分支與 `0.5` 邊界行為 | `Ch04`, `Ch05`<br>**實作**：`Lab01_simple_graph.ipynb` |
| **Hour 3** | **State 設計與 Tool 執行上下文隔離**<br>・TypedDict vs Pydantic Schema、Reducer（`add_messages` / `operator.add`）與 Annotation<br>・血淚教訓：為什麼「店別／身分」絕不能交給 LLM 從對話猜，而應從執行上下文注入？<br>・實作：同訂單號 `A17` 在不同門市身分下查詢，驗證零越權資料外洩 | `Ch06`<br>**實作**：`Lab02_order_tool.ipynb` |

- **Unit 1 驗收標準**：學員跑通 Lab 01 邊界測試，並在 Lab 02 證明「西店查無訂單時，不會順手洩漏北店資料」。

---

### Unit 2（Hour 4–6）｜底層運作與持久化：Pregel 執行模型與 Checkpointer

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 4** | **Pregel 執行模型內幕：Super-step 與 Channels**<br>・拆解 LangGraph 底層如何以 Pregel super-step 推進狀態<br>・平行節點寫入同一個欄位的衝突錯誤（`InvalidUpdateError`）與 Reducer 解法<br>・圖中迴圈（Cycle）與 `recursion_limit` 停損保護 | `Ch07` + `Ch07.ipynb` |
| **Hour 5** | **Persistence 與 Checkpointer：讓 Agent 記得自己做到哪裡**<br>・短期記憶（Thread 級狀態）原理：`InMemorySaver` vs `SqliteSaver` vs `PostgresSaver`<br>・`configurable={"thread_id": ...}` 設計與多使用者會話管理<br>・`get_state()` 與 `get_state_history()` 檢查點檢視 | `Ch08` + `Ch08.ipynb` |
| **Hour 6** | **動手實戰：跨程序重啟的持久化對話與狀態檢查**<br>・模擬程序崩潰重啟：關閉並重新開啟 SQLite 連線，從上一個 Checkpoint 接續對話<br>・實作任務：為多店客服機器人加上持久化對話記憶與歷史紀錄檢視命令 | `Ch08.ipynb` 延伸練習 |

- **Unit 2 驗收標準**：能說出 Super-step 推進順序、故意製造並修復一次 Reducer 狀態覆寫衝突，並完成 SQLite 跨連線恢復實驗。

---

### Unit 3（Hour 7–9）｜Streaming 事件流、Human-in-the-Loop 與 Time Travel

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 7** | **Streaming 與事件流：打造「有體感」的即時回應**<br>・5 種串流模式比較：`values`、`updates`、`messages`、`custom`、`debug`<br>・在節點內透過 Stream Writer 推送自訂進度事件（給前端顯示「正在查詢倉庫...」）<br>・同步與非同步 `astream` 在實務上的差異 | `Ch10` + `Ch10.ipynb` |
| **Hour 8** | **Human-in-the-Loop：`interrupt()` 與 `Command(resume=...)`**<br>・靜態中斷（`interrupt_before`）vs 動態中斷（`interrupt()`）的選型<br>・🩸 **最大踩坑提醒**：`resume` 會從被中斷節點的**第一行重新執行**！絕不可把發信／扣款寫在 `interrupt()` 之前<br>・Time Travel：從歷史 Checkpoint 分叉重跑（`update_state` + `checkpoint_id`） | `Ch11` + `Ch11.ipynb` |
| **Hour 9** | **實作：退款人工審核工作流（反序核決壓力測試）**<br>・模擬兩筆退款申請同時掛起等待店長核決<br>・將兩張核決單反序送回，驗證核准與拒絕是否各自回到正確案件與正確金額 | **實作**：`Lab03_refund_review.ipynb` |

- **Unit 3 驗收標準**：通過 Lab 03 反序核決驗證，並能在程式中正確標示 `interrupt()` 前後不可放副作用的邊界。

---

### Unit 4（Hour 10–12）｜Durable Execution 容錯設計、Functional API 與期末實戰

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 10** | **Durable Execution 與 Fault Tolerance**<br>・為什麼「畫面逾時」不等於「對方沒建單」？（呼應《阿琴的四十五分鐘》第 6 回）<br>・拆開「流程狀態」與「外部領域交易紀錄」、冪等鍵（Idempotency Key）設計與 `@task` 封裝<br>・三種 Durability Mode（`exit` / `async` / `sync`）與成本權衡 | `Ch09` + `Ch09.ipynb` |
| **Hour 11** | **Functional API 與 Graph API 選型對照**<br>・使用 `@entrypoint` 與 `@task` 以一般 Python 控制流寫出同樣具備持久化與中斷能力的 Agent<br>・⏱ 三秒判斷：什麼情境該用 `StateGraph`，什麼情境用 Functional API 更乾淨？ | `Ch13` + `Ch13.ipynb` |
| **Hour 12** | **期末綜合實戰與成果驗收：可恢復的物流派單系統**<br>・完成 Lab 06：模擬配送端已建單但前端斷線逾時，重開 SQLite 連線後恢復執行<br>・進階挑戰：在第二台平板故意改動單號，觀察未做冪等保護的災難與修復方式<br>・全班覆盤：繪製自己公司流程的 5 欄交班卡與 LangGraph 架構草圖 | **實作**：`Lab06_durable_dispatch.ipynb`<br>`STORY.md` 五欄交班卡 |

- **Unit 4 驗收標準**：Lab 06 經斷線模擬與 SQLite 重連後，外部配送單紀錄**嚴格僅有一筆**，且無人工重複建單。

---

## 五、講師備課提醒與待補項目

- **既有素材涵蓋率 95%**，可直接作為首發課程招生。
- **建議補強（約 0.5 天備課量）**：
  1. 從 `Ch10.ipynb` 與 `Ch11.ipynb` 抽取 1 份 20 分鐘迷你挑戰題（在串流過程中觸發 `interrupt()` 並用 Time Travel 回退一步修正輸入），放在 Hour 8 末段做過渡。
  2. 若為企業全日班，可在 Hour 1 開場直接套用 [`STORY.md#帶進教室`](../STORY.md#帶進教室) 的 15 分鐘三張角色卡破冰活動，課堂參與感極佳。

---

## 六、半導體業進階情境延伸（企業內訓／高複雜度案例替換指南）

若本課對象為晶圓廠、封測廠（OSAT）或半導體材料商，可在保留相同 LangGraph 技術骨幹的前提下，將核心實作直接升級對應為 [`semiconductor-scenarios.md`](semiconductor-scenarios.md) 中的高複雜度工業案例：

| 原課堂單元與基底 Lab | 半導體進階替換情境 | 增加的真實工程複雜度 |
|---|---|---|
| **Unit 1（`Lab02` 身分隔離）** | **跨客戶客規與 Lot 狀態查詢（S5）** | 同一批產品編號對應多家 NDA 客戶；強制從登入租戶上下文注入 `customer_id`，防止客戶 B 透過對話套話撈出客戶 A 的封裝規格或交期 |
| **Unit 3（`Lab03` 反序 HITL）** | **8D 異常 D3 緊急圍堵（Hold Lot）併發核決（S2）** | 同時發生兩起不同產線的 SPC OOC / RMA 異常，QE 與製程主管反序核決 Hold / Release 批號，確保指令精準回到原 `rma_id` 且不誤放不良品 |
| **Unit 4（`Lab06` 可恢復派單）** | **跨廠 ArF 光阻／特氣緊急調撥防重複下單（S1）** | 竹科／南科／中科 WMS + ERP 跨廠調撥；模擬 ERP 建單後斷線，驗證 SQLite/PostgreSQL Checkpointer 恢復後絕不重複開立百萬元特化採購單（PO） |

> 若需將上述情境擴展為完整 12 小時半導體製造專班，請直接參考 **[課程 7｜半導體製造 AI Agent 實戰](07-semiconductor-process-8d-supplychain.md)**。
