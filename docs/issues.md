# 問題與風格修正清單（Issues）

> 本檔登記 Prompt 風格漂移、生成瑕疵、書單資料缺漏或工具鏈待修正事項，格式與規則見 [AGENTS.md](../AGENTS.md) 第三章第 3 節。
> 標題五段依序為：編號（`UR-NNN`）、狀態（`open` / `fixed` / `wontfix`）、相關檔案、位置、問題分類。修正時就地改狀態並追加「處理」行，不得刪除條目；新編號以 `stage_issues.py --next-id` 取得。

---

### UR-001 | fixed | prompts/system-instructions.md | 2:3 單書封面海報文字規範 | 書目識別資訊缺漏
- **問題**：初版 `2:3` 規範僅要求放「書名（或簡短副標）」與「作者姓氏」，導致試產 `NO.01` 三版海報母圖時僅顯示《渾沌》而省略副標《開創一門新科學》與完整中文作者，未來同主題藏書增加時將難以在首頁書架直接辨識具體書目與作者。
- **建議解法**：將 `2:3` 明確定位為「單書封面海報（Book Cover Poster）」，規範必須完整保留書本原名（含副標）與完整作者姓名（不可只留姓氏，可中英並列）。
- **處理**：已更新 [prompts/system-instructions.md](../prompts/system-instructions.md) 與 [books/01-chaos.md](../books/01-chaos.md)，待選定 V1/V2/V3 構圖骨架後重產並驗證全稱字體清晰度。
- **發現於**：docs/log.md [2026-11-25 19:31]（Antigravity by Google DeepMind）

### UR-002 | open | assets/cards/01-chaos-card.jpg | 3:4 概念學習圖卡右下角關鍵字 | 中文字形微瑕
- **問題**：`assets/cards/01-chaos-card.jpg` 下方第三欄關鍵字 `03 分岔` 的「岔」字底部「山」部多出一道橫筆劃；其餘版面、配色與軌跡分岔圖解均符合規範。
- **建議解法**：後續若作為作業最終繳交圖卡，可局部修圖修正「岔」字或以 SVG／排版文字覆寫標籤層。
- **發現於**：docs/log.md [2026-11-25 19:40]（Antigravity by Google DeepMind）

### UR-003 | fixed | prompts/experiments/09-contour-field-typographic-system.md | 2:3 海報與 3:4 圖卡主圖 | 風格漂移
- **問題**：以渾沌海報 `pic/tests/09/海報/01-渾沌/母圖/01-poster-01.jpg` 當參考圖生成其他書時，主圖被帶成渾沌的雙葉團塊，蓋掉各書的視覺隱喻（尼采海報 1、2，時間海報 1、3，自由意志海報 1、3 與圖卡 2 大圖）。
- **建議解法**：海報與圖卡改為不附參考圖，線條畫法改以 09「線條技法庫」T0–T4 的文字描述寫進各書 md 的視覺隱喻；`run-noref` 流程已採用。橫幅、書籤是否也改為不附圖待實測。
- **發現於**：docs/log.md [2026-12-04 14:22]（Claude Code）

### UR-004 | open | prompts/system-instructions.md | 2:3 海報文字與線場 | 文字錯誤
- **問題**：第一次用通用提示詞實測（AI 模式 9334、不附參考圖，07 悲傷幾何學海報，`pic/tests/通用提示詞/07-grief-poster-aimode-1.png`，848x1264）。風格大致對：純白底、黑色細線、藍線只有 5 條加 3 點、左側白欄、巨字壓在線場上；主角選 M2「軌跡上的跳躍」，畫成等距台階斷層。文字錯 3 處：巨字「悲傷」印成「悲傷傷」，「傷」多了一個；英文書名變成兩行「Geometry of Grief: Reflections／Geemetry of Grief: Loss, and Life」，Geometry 拼錯、少了 on Mathematics，Geometry of Grief 重複一次；作者 Michael Frame 印了兩次。線場右中段出現十字交叉網格，有尖銳折角，違反第一節第 5 條禁止事項。回覆也跳過了第五節的 3 行生成規劃，直接出圖。
- **建議解法**：通用提示詞第一節第 4 條加入「每段文字只印一次；巨字的字數與 yaml theme 相同」；數學學科傾向補一句「階梯、投影平面也用同方向的平行線，不畫交叉格線」。改完後換 Gemini 網頁版附數學海報參考圖重測，比較附圖與不附圖的差別。
- **發現於**：docs/log.md [2026-12-06 13:41]（Claude Code）
- **處理**：2026-12-06 依使用者指示改為附同學科、同圖片類型的全部參考圖。同一份提示詞在 AI 模式 9334 重測：附數學海報 2 張時漏英文書名、多出 md 沒有的「微小分形」；附全部 8 張時文字全對，線場也沒有交叉格線（`pic/tests/通用提示詞/07-grief-poster-aimode-ref8-1.png`）。通用提示詞的使用說明已改成附全部參考圖。只驗證了一張，四本書四種類型都測過再改為 fixed。
