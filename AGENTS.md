# AGENTS.md - Unread / Read 專案維護手冊

> 本手冊為 **Unread / Read**（四學科藏書視覺誌與統一風格圖像生成 Agent 專案）之維護規範。
> 全份 `AGENTS.md`、`docs/log.md`、`docs/issues.md`、`docs/todo.md` 嚴格禁止使用任何表情符號（Zero-Emoji）。

---

## 一、專案定位與核心架構

本專案結合兩項目標：
1. **統一風格生圖 Agent（第十二週作業）**：以不可變的物理媒介與色彩憲法，穩定生成展覽海報（2:3）、概念學習圖卡（3:4）、書單封面（16:9）與藏書票插畫（1:1）。
2. **個人四學科購書視覺檔案**：長期紀錄購入的 **物理（Physics）**、**數學（Mathematics）**、**心理學（Psychology）** 與 **哲學（Philosophy）** 書籍，以 `STATUS: UNREAD` / `STATUS: READ` 追蹤閱讀狀態。

### 目錄與職責

| 路徑 | 職責 | 修改原則 |
|---|---|---|
| `AGENTS.md` | 專案總規範、目錄架構、追蹤格式與 Git 協作鐵律（全專案唯一的目錄架構說明） | 規範變更須寫日誌並經使用者確認 |
| `README.md` | 給人看的短總覽，不重複目錄架構 | 定位或規範大改時同步 |
| `prompts/system-instructions.md` | 唯一通用提示詞：風格、四種圖片類型骨架、學科 > 圖片類型、參考圖用法；文末列參考圖庫（150 張，不附本書自己的圖） | 每次微調須記錄版本與原因 |
| `prompts/tools/` | 輔助腳本（書籤三聯圖切單條、選片匯出與分類；舊腳本待 TD-009 取代）；`build_site.py` 產生展示網站的縮圖與 `site/data.js` | 路徑或流程改變時同步 Skill |
| `books/all-books.md` | 唯一書單：全部藏書、英文書名、作者、編號 `NO.XX`、閱讀狀態 | 依實際購書與閱讀狀態更新 |
| `books/NN-key.md` | 單書內容 md（只寫內容，不寫畫法），由 book-analysis Skill 寫出 | 要改格式先改 Skill，再照 Skill 套用 |
| `assets/` | 定稿成品，也是參考圖庫：`posters/`（2:3）、`cards/`（3:4）、`covers/`（16:9 橫幅）、`bookmarks/`（三張並排書籤） | 只收使用者選定的圖 |
| `site/` | 展示網站（靜態，可本機雙擊開啟）：`index.html`、`style.css`、`app.js`；`data.js` 與 `img/`（網頁用 WebP）由 `prompts/tools/build_site.py` 從單書 md、`books/all-books.md`、`assets/` 與 `pic/<平台>/` 頂層產生，不手改 | 加書、加圖或改閱讀狀態後重跑 `build_site.py`；推送後由 `.github/workflows/pages.yml` 自動發布到 https://zhi816.github.io/Unread-Read/；改字型或版面時要一併確認 Windows 的顯示（Mac 字型之後接 `site/fonts/` 的網頁字型與 Noto Sans TC），改 CSS、JS 要同步更新 `index.html` 的 `?v=` 版本號 |
| `docs/process.md` | 製作流程說明（作業步驟三）：Agent 組成、下指令方式、風格修正過程 | 流程有重大改變時補充 |
| `docs/log.md` | 操作歷史紀錄（只追加，不刪改） | 寫入前先執行 `log_time.py`，寫完即提交 |
| `docs/issues.md` | 問題與風格漂移追蹤清單（`UR-NNN`） | 就地改狀態，不得刪除條目 |
| `docs/todo.md` | 未完成工作、待確認事項與交接清單（`TD-NNN`） | 完成或經同意放棄時直接刪除條目 |
| `.agents/skills/book-analysis/` | 單書流程：查資料、寫單書 md；生圖交給 image-gen | 跨工具標準技能（`.claude/skills/` 為轉介檔） |
| `.agents/skills/image-gen/` | 生圖流程：排任務、組提示詞、送 AI 模式／Flow／ChatGPT、核對、選片網頁 | 同上 |
| `.agents/skills/git-sync-guardian/` | 版本同步與安全提交工具鏈 | 同上 |
| `pic/` | 私有圖片倉庫 `zhi816/Unread-Read-pic`，主倉庫 `.gitignore` 排除。生成的圖依工具分資料夾：`aimode/`（Google AI 模式）、`flow/`（Google Flow）、`jimeng/`（即夢）、`chatgpt/`（ChatGPT），每張附提示詞，各資料夾 `README.md` 記錄核對結果；`archive/` 為正式階段之前的實測圖與外部參考圖 | 以 `safe_commit_push.py --pic` 另行提交；外部參考圖不得複製進主倉庫；新資料夾用英文名 |
---

## 二、視覺與提示詞唯一真相來源

所有生圖風格規則、色彩預算（65% 純白 `#FFFFFF` / 25% 純黑 `#0A0A0A` / 10% 單一學科重點色）與反面禁忌，一律以 [`prompts/system-instructions.md`](./prompts/system-instructions.md) 為準：

- 物理 Physics：`#FF4F00`（國際信號橙）
- 數學 Mathematics：`#2662FE`（亮鈷藍）
- 心理學 Psychology：`#0FA05C`（翡翠綠）
- 哲學 Philosophy：`#D80C65`（胭脂洋紅）
- 綜合總覽 Archive：`#8843DB`（電光紫）

若於生圖實測中發現風格漂移（例如出現 3D 塑膠光澤、文字過多或色票跑掉），應將問題現象與修正策略登記於 `docs/issues.md`，並同步更新 `prompts/system-instructions.md`，方便後續整理作業步驟三之「製作流程說明」。

---

## 三、AI 核心作業流程（SOP）

### 1. 接手脈絡（Handoff）
開工前依序執行：
1. `python3 .agents/skills/git-sync-guardian/scripts/status.py`（同時確認主倉庫與 `pic/` 私有圖片倉庫；落後或 `pic/` 尚未 clone 時先執行 `sync.py`）。
2. `git log --oneline -10`（查看近期提交）。
3. 完整閱讀 `docs/todo.md` 與 `docs/issues.md` 中 `open` 條目。
4. 需要近期細節時執行 `python3 .agents/skills/git-sync-guardian/scripts/log_tail.py -n 3`（不須整份讀取 `docs/log.md`）。

### 2. 操作日誌規範 `docs/log.md`
- 嚴格 **Append-only**（只追加於檔尾，不得改寫或刪除既有條目）。
- 寫入條目前先執行 `python3 .agents/skills/git-sync-guardian/scripts/log_time.py` 取得臺北時間（`YYYY-MM-DD HH:MM`）。
- 條目第一點必須寫明執行代理名稱與底層模型版本，格式如下：

```markdown
## [YYYY-MM-DD HH:MM] <類型：init|update|prompt|asset|fix|rule> | <一句話摘要>
- **執行代理**：<代理名稱>
- **模型版本**：<實際模型名稱>
- **具體變更**：<說明修改或產出內容；若有完成待辦需寫明 TD-NNN>
```

### 3. 問題清單規範 `docs/issues.md`
- 記錄風格漂移、Prompt 缺陷、版面錯誤或流程缺漏。
- 新增前執行 `python3 .agents/skills/git-sync-guardian/scripts/stage_issues.py --next-id` 取得 `UR-NNN` 流水號。
- 狀態僅限 `open`、`fixed`、`wontfix`；不得刪除條目。格式如下：

```markdown
### UR-001 | open | prompts/system-instructions.md | 海報版型 | 風格漂移
- **問題**：具體描述出現的問題（例如生成時誤出現 3D 陰影或英文拼字錯誤）。
- **建議解法**：預計如何調整規範或參考圖。
- **發現於**：docs/log.md [YYYY-MM-DD HH:MM]（執行代理）
```

### 4. 待辦清單規範 `docs/todo.md`
- 記錄尚未完成之工作與需等使用者決定之事項；完成或經同意放棄時**直接刪除條目**（並在當次 `docs/log.md` 註明編號）。
- 新增前執行 `python3 .agents/skills/git-sync-guardian/scripts/stage_todo.py --next-id` 取得 `TD-NNN` 流水號。
- 狀態：`open`（可接手）、`waiting`（須等使用者提供資料或拍板）、`doing`（進行中）。
- 範圍：`prompt`、`books`、`assets`、`docs`、`rule`、`skill`。
- 格式如下：

```markdown
### TD-001 | open | prompt | 一句話說明要做什麼
- **內容**：具體任務與涉及檔案。
- **完成條件**：做到什麼程度算完成。
- **等待**：（狀態為 waiting 時必填）
- **來源**：登記日期、執行代理。
```

---

## 四、版本控制與多 AI 協作協定

本專案強制使用 `.agents/skills/git-sync-guardian/` 管理 Git 流程，完整細則見 [`SKILL.md`](./.agents/skills/git-sync-guardian/SKILL.md)：
1. **提交必含推送**：統一使用 `safe_commit_push.py`，禁止只 commit 不 push。
2. **只提交自己的修改**：嚴禁 `git add -A` 或 `git add .`，必須逐一列出相對檔案路徑。
3. **共用檔逐條暫存**：`docs/log.md`（`--agent`）、`docs/issues.md`（`--issue UR-NNN`）、`docs/todo.md`（`--todo TD-NNN`）由腳本自動逐條組出暫存內容。
4. **寫入日誌即提交**：工作完成並追加 `docs/log.md` 後，應於同一回合提交並推送（使用者要求暫緩時除外）。
5. **雙倉庫分工**：主倉庫只收定稿成品；外部參考圖、候選圖與實測輸出放 `pic/` 私有倉庫，另以 `safe_commit_push.py --pic` 提交。細則見 `SKILL.md` 鐵律第 5 條。
6. **只更新待辦免寫日誌**：若本次僅新增或更新 `docs/todo.md`（無實質成品變更），可直接提交，不須另寫日誌。
