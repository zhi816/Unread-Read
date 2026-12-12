# Unread / Read 操作日誌 (Operation Log)

> 本日誌為嚴格按時間追加（Append-only）之紀錄，完整追蹤專案架構、Prompt 調整、書單擴充、圖像成品產出與問題修正。
> **日誌追溯規範**：每一次寫入均須先執行 `log_time.py` 取得臺北時間，並在第一條明確標註「執行代理」與「模型版本」。全篇嚴格禁止使用任何表情符號。

---

## [2026-11-25 17:56] init | 建立專案追蹤架構與 git-sync-guardian 單倉庫優化版
- **執行代理**：Antigravity by Google DeepMind
- **模型版本**：Gemini 4 Hydrogen
- **架構導入**：參照 Epoch-Kairos 建立 `AGENTS.md`、`docs/log.md`、`docs/issues.md`、`docs/todo.md` 四檔追蹤體系，並依單倉庫與跨平台需求精簡優化。
- **技能移植**：建立 `.agents/skills/git-sync-guardian/`（純 Python 腳本群，含首次提交安全處理、臺北時間校驗與 `UR-NNN` / `TD-NNN` 逐條暫存）及 `.claude/skills/git-sync-guardian/` 轉介檔。
- **待辦建立**：登記 `TD-001` 與 `TD-002` 於 `docs/todo.md`，追蹤書籍資料填入與 AI 專案實測產圖。

## [2026-11-25 18:44] update | 登記第一本購入書籍 NO.01《渾沌：開創一門新科學》
- **執行代理**：Antigravity by Google DeepMind
- **模型版本**：Gemini 4 Hydrogen
- **具體變更**：將使用者購入的第一本書《渾沌：開創一門新科學》（*Chaos: Making a New Science*，James Gleick 著）登記至 `books/reading-list.md` 的 `NO.01`（物理 Physics，重點色 `#FF4F00`），預設狀態為 `STATUS: UNREAD`，並擬定核心視覺命題（勞倫茲奇異吸引子／從紊亂中浮現秩序）待確認後啟動母圖試作。

## [2026-11-25 19:24] prompt | 調整 16:9 版型為單書內頁橫幅並建立 NO.01 腳本與母圖候選
- **執行代理**：Antigravity by Google DeepMind
- **模型版本**：Gemini 4 Hydrogen
- **具體變更**：
  - 更新 `prompts/system-instructions.md`，將第 3 種 `16:9` 版型由單純書單封面擴充為「單書內頁橫幅／專題封面（Banner / Cover）」，使其可隨每本書持續產出作為詳情頁頂部主視覺。
  - 新增 `books/01-chaos.md`，定稿 `NO.01`《渾沌：開創一門新科學》於 `2:3` 海報、`16:9` 橫幅與 `3:4` 概念圖卡三種用途之文字腳本與視覺隱喻。
  - 試產 3 版 `NO.01` 單書海報母圖候選（建築極簡版、刊物編輯版、科學策展圖譜版），待使用者選定 1 版作為正式風格母圖。

## [2026-11-25 19:31] fix | 修正 2:3 封面海報須保留完整書名與作者全名（UR-001）
- **執行代理**：Antigravity by Google DeepMind
- **模型版本**：Gemini 4 Hydrogen
- **具體變更**：依使用者審閱意見，將 `prompts/system-instructions.md` 中 `2:3` 單書海報明確定義為封面海報，並由簡稱／作者姓氏修正為必須保留完整書名原稱（含正副標）與完整作者姓名；同步更新 `books/01-chaos.md` 腳本並於 `docs/issues.md` 登記 `UR-001`（`fixed`）。

## [2026-11-25 19:40] asset | 完成 NO.01《渾沌》四種比例統一風格成品與書籤規範擴充
- **執行代理**：Antigravity by Google DeepMind
- **模型版本**：Gemini 4 Hydrogen
- **具體變更**：
  - 於 `prompts/system-instructions.md` 新增第 5 種「書籤 Bookmark（`9:16` 直長構圖，中軸預留 `1:3` 實體裁切安全區）」版型規範。
  - 依 V2 瑞士網格排版重產保留完整書名與完整作者之 `2:3` 封面海報母圖 `assets/posters/01-chaos-poster.jpg`。
  - 以該母圖為風格基準，生成同風格之 `16:9` 單書內頁橫幅 `assets/covers/01-chaos-banner.jpg`、`3:4` 概念學習圖卡 `assets/cards/01-chaos-card.jpg` 及 `9:16` 藏書書籤 `assets/bookmarks/01-chaos-bookmark.jpg`。
  - 於 `books/01-chaos.md` 補入四張成品內嵌預覽方便 GitHub 行動端直接閱覽，並於 `docs/issues.md` 登記 `UR-002` 記錄學習圖卡「岔」字微瑕。


## [2026-11-26 00:17] prompt | 建立八版實驗指令並紀錄跨輪美學收斂至純線條位移系統
- **執行代理**：Antigravity by Google DeepMind
- **模型版本**：Gemini 4 Hydrogen
- **具體變更**：
  - 補充調研 `style-consistency-ai`、`Awesome-Nano-Banana-images`、`awesome-gpt-image-2-prompt` 及 `anthropics/skills`（`canvas-design`）兩段式宣言架構，並確立堅持純 AI 一次生圖（不用程式疊字）之作業原則。
  - 於 `prompts/experiments/` 建立 `01` 至 `08` 共八版實驗提示詞，依實測逐步修正「技術規格漏印（`0.75pt` 等）」、「`Flat-lay` 縮版模糊」、「弧形彎字與雙渦旋徽章化」、「置中三明治構圖」、「特定書目範例污染通用性」及「鈔票雕版寫實五官與貼白塊補丁」等問題，最終收斂出統一的純線條位移浮雕系統 `prompts/experiments/08-line-displacement-system.md`。
  - 同步於 `docs/discussion-notes.md` 新增第六章完整紀錄上述測試診斷與決策脈絡，作為作業步驟三「製作流程與修正紀錄說明」素材；並於本機 `assets/candidates/` 保留三版 `NO.01` 前期試產候選圖（未入庫）。

## [2026-11-26 00:25] fix | 移除 08 階梯錯位與原型混搭以消除鋸齒條紋
- **執行代理**：Antigravity by Google DeepMind
- **模型版本**：Gemini 4 Hydrogen
- **具體變更**：依實測輸出與模型規劃文本診斷（`波紋摺疊＋階梯狀錯位＋多原型混搭`導致右側生成鋸齒斑馬折紙雜訊），修訂 `prompts/experiments/08-line-displacement-system.md`：拔除摺疊／階梯錯位與線條粗硬折斷條款，改強制「平滑連續、互不相交細線＋柔和半調點陣」且每次嚴格單選一項原型；同步更新 `docs/discussion-notes.md` 補充該輪診斷紀錄。

## [2026-12-02 21:47] prompt | 依使用者參考圖建立 09 等高線場與巨字咬合系統
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：
  - 診斷 `01`–`08` 成品不滿意主因為版面（字圖分家、字級對比不足、白名單拿掉資訊層、禁止置中過度），非插圖畫法。
  - 新增 `prompts/experiments/09-contour-field-typographic-system.md`：整片出血等高線場、三層字級（巨字／中字／僅拉丁與數字之微字）、字圖咬合二選一、網格截止白欄，並附每次生圖之參考圖附圖法與防抄字說明。
  - 新增 `prompts/references/README.md` 記錄參考圖分組（L／A／B）與排除理由；外部參考圖僅存本機，於 `.gitignore` 排除。
  - 於 `docs/discussion-notes.md` 新增階段 D 紀錄並更新待驗證清單。

## [2026-12-02 21:55] rule | 建立私有圖片倉庫 pic/ 並讓同步工具同時處理雙倉庫
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：
  - 依使用者決定比照 Epoch-Kairos 之 Mine-RAW 架構，建立私有倉庫 `zhi816/Unread-Read-pic`，clone 於主倉庫 `pic/`（主倉庫 `.gitignore` 排除）；將 8 張外部參考圖與 3 張 `NO.01` 候選圖移入 `pic/references/`、`pic/candidates/`，並建立 `pic/tests/` 供各版實測輸出。主倉庫移除 `prompts/references/README.md`（改存於私有倉庫）。
  - `git-sync-guardian` 新增 `scripts/repos.py` 集中倉庫位置；`status.py`、`sync.py` 改為同時檢查與合流兩個倉庫，`pic/` 缺失時 `sync.py` 自動 clone；`safe_commit_push.py` 新增 `--pic` 於私有倉庫提交。已於模擬新機器驗證自動 clone。
  - `SKILL.md` 新增鐵律第 5 條「雙倉庫分工」，`AGENTS.md` 目錄表與協作協定同步更新；`09` 附圖使用法與 `docs/discussion-notes.md` 改指向 `pic/`。

## [2026-12-02 22:27] rule | 依 09 首輪實測重新校準四學科與總覽重點色
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：
  - 保存 09 首輪《渾沌》2:3 實測圖至私有倉庫 `pic/tests/09/01-poster-01.jpg`。
  - 依使用者回饋（酒紅、墨綠偏暗，與物理橙不一致），以 OKLCH 亮度與彩度量測後改訂色票：數學 `#2662FE`、心理學 `#0FA05C`、哲學 `#D80C65`、綜合總覽 `#8843DB`，物理 `#FF4F00` 不變；更新 `AGENTS.md`、`README.md`、`books/reading-list.md`、`prompts/system-instructions.md`、`prompts/experiments/09-contour-field-typographic-system.md`，並於 `docs/discussion-notes.md` 階段 D 記錄量測依據。

## [2026-12-02 23:21] prompt | 09 改為版型各自獨立的構圖骨架與文字白名單
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：
  - 保存 09 第二輪實測之學習圖卡與書籤至私有倉庫 `pic/tests/09/01-card-01.jpg`、`pic/tests/09/01-bookmark-01.jpg`；兩張皆沿用海報骨架，學習圖卡文字過少，書籤比例錯誤。
  - 重寫 `prompts/experiments/09-contour-field-typographic-system.md` 第三節以後：共用部分只留線條、色彩、字體；新增第四節四種版型各自的骨架與文字白名單（學習圖卡改為三格圖解＋三欄註解、巨字改用階段數字；橫幅改上線場下白帶；書籤改滿版直長中軸通道）；附圖使用法補充每種版型開新對話與比例設定建議；待驗證重點新增第 5 條。
  - 於 `docs/discussion-notes.md` 階段 D 記錄本輪診斷。

## [2026-12-03 01:05] update | 登記首批三本書並完成 TD-001
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依使用者提供之書單更新 `books/reading-list.md`：物理 `NO.01`《渾沌：開創一門新科學》、`NO.03`《時間的秩序》，哲學 `NO.02`《當尼采哭泣》（使用者決定歸入哲學）；未填的數學、心理學佔位改為 `NO.XX`。書單已達 3 本，完成並刪除 TD-001。

## [2026-12-03 02:14] asset | 三通路並行生成三本書共 92 版候選圖
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：
  - 以子代理 `gemini-web`（Plus）、`gemini-web-pro`（Pro，新開專用 Chrome 9335）、`ai-mode` 三條通路生成候選圖，全部存於私有倉庫 `pic/tests/09/`：《渾沌》1:3 書籤 30 版（每張 1:1 並排三張再切開）、《當尼采哭泣》與《時間的秩序》各 31 版（海報 8、學習圖卡 8、橫幅 6、書籤 9），總覽圖在 `pic/tests/09/overview/`，待使用者挑選。
  - Gemini App 任務模式可生圖但無法存檔，改不用於生圖；Plus 5 小時額度用盡後未完成的 22 張改由 ai-mode 補做。
  - ai-mode 附他書參考圖時會照抄其文字與版面（11 張受影響），已不附參考圖重跑並將規則寫入子代理 Skill。

## [2026-12-03 09:39] update | 書單新增 NO.04 至 NO.08 五本書
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依使用者提供之書影更新 `books/reading-list.md`：物理 `NO.04`《悖論》、`NO.06`《詹姆斯·韋伯太空望遠鏡》、`NO.08`《重力簡史》，心理學 `NO.05`《我們真的有自由意志嗎？》，數學 `NO.07`《悲傷幾何學》；學科歸類由執行代理依內容判斷，待使用者確認。

## [2026-12-03 10:08] prompt | 新增 V 組瑞士網格參考圖並更新 09 附圖使用法
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：從使用者提供的影片擷取 13 個畫面，裁掉浮水印後存為私有倉庫 `pic/references/V-01` 至 `V-13`，並於其 README 標註可借用的排版手法；`prompts/experiments/09-contour-field-typographic-system.md` 附圖使用法新增 V 組搭配方式，並註明 ai-mode 不附參考圖。

## [2026-12-04 08:53] prompt | 學習圖卡改為多文字知識卡骨架
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依使用者拍板（以 `pic/tests/09/chaos-k/` 三張渾沌知識卡為準），`prompts/experiments/09-contour-field-typographic-system.md` 第四節 B 由「三格圖解＋三欄註解」改為多文字知識卡：講原理（解剖圖式）、拆步驟（編號步驟）、做圖鑑（標本格）三種骨架輪替，文字白名單改為「提示中逐字列出的全部文字」；附圖使用法改為只附該書海報當畫風參考，並記下提示詞不可含「浮水印」。另登記 TD-004（以新格式重做 NO.01–NO.08 圖卡，等使用者決定張數）。同日稍早：ai-mode 夜間補跑完成悲傷幾何學、重力簡史、自由意志、韋伯各 25 張並重跑文字錯誤圖，已提交 pic 倉庫。

## [2026-12-04 09:44] books | 新增 NO.07 悲傷幾何學內容分析範本
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：使用者指出悲傷幾何學的圖沒有對應書的內容（原提示詞的隱喻僅由 reading-list 一行命題推想）。依出版社頁面、作者訪談與書評整理 `books/07-grief.md`：核心論點（悲傷三條件、人生軌跡投影成故事與斷層、悲傷的自相似）、章節、五個視覺隱喻（斷層、投影、套疊、霧中光、摺一次）、新核心提問、三張多文字學習圖卡逐字內文與供腳本讀取的 yaml。登記 TD-005（其餘七本比照辦理，等使用者確認範本）。

## [2026-12-04 09:54] prompt | 生圖腳本改讀各書分析 md，外國作者改用英文原名
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：新增 `prompts/tools/gen_prompts.py`（由暫存區移入主倉庫），讀取 `books/NN-<key>.md` 第五節 yaml 產生海報、橫幅、書籤提示詞；`books/01-chaos.md` 改寫為新分析格式（五個核心想法、隱喻庫、核心提問改為「亂中藏著秩序嗎？」）。依使用者決定，外國作者一律只用英文原名、不用中文譯名，已寫入 09 第五節通用文字規則並更新兩份 md。悲傷幾何學依新 md 重生中，舊版 25 張移至 `pic/tests/09/grief-v1/`（TD-005 進行中）。

## [2026-12-04 13:50] update | 其餘六本書的內容分析 md 完成，生圖腳本加入學習圖卡
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：使用者確認 07-grief 範本後，比照撰寫 `books/02-nietzsche.md`、`03-time.md`、`04-paradox.md`、`05-freewill.md`、`06-webb.md`、`08-gravity.md`（書目、核心想法、章節、視覺隱喻庫與避用清單、文字設定、三張學習圖卡逐字內文、生圖 yaml、來源）。各書舊版海報的泛用意象（尼采的兩張側臉、悖論的莫比烏斯環）列入避用。`prompts/tools/gen_prompts.py` 新增學習圖卡模式：讀 md 第四節產生 card-k1..3，主圖代號對回視覺隱喻庫；去重函式補上巨字與書名同字的情況（悖論）。TD-005 改為 doing，剩下生圖。

## [2026-12-04 13:53] rule | 學習圖卡每本固定三張，內文一律寫在書的分析 md
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依使用者決定，每本書的學習圖卡固定三張（講原理、拆步驟、做圖鑑各一），逐字內文寫在 `books/NN-<key>.md` 第四節，提示詞由 `gen_prompts.py` 產生，已寫入 09 第四節 B（並把「橙色編號圓點」改為學科色）。`books/01-chaos.md` 第四節由 chaos-k 三張提示詞改寫為同一格式，資料欄作者改為 James Gleick，標示舊版兩個已知問題。刪除 TD-004（張數與順序已定，併入 TD-005）。

## [2026-12-04 14:22] prompt | 新增線條技法庫，八本書視覺隱喻改寫為技法描述，海報與圖卡改為不附參考圖
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依使用者提供的點線面素材（存於 pic `references/` T 組，不進主倉庫），在 09 第一節新增「線條技法庫」T0 等高線場、T1 位移浮雕、T2 疏密繞行、T3 斷續點線、T4 多中心渦旋，並列出不學的部分（實心黑、灰階、寫實人像、外輪廓插畫）。八本書 md 的視覺隱喻表加「技法」欄並改寫畫面描述，生圖 yaml 同步；`gen_prompts.py` 的風格段落改為「形體只由線條的錯位、彎折、疏密或斷續浮現」，方框說明不再印出「說明：」。第一批六本書生圖發現參考圖造成主圖雷同，登記 UR-003，海報與圖卡改為不附參考圖。第一批已完成並核對：尼采海報 3、圖卡 2，時間海報 3，自由意志海報 3、圖卡 2，韋伯海報 2；尼采海報 1 多出「詹」字，移至 rejected。

## [2026-12-04 14:26] update | 新增生圖總覽頁產生器，方便使用者挑選版本
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：新增 `prompts/tools/make_gallery.py`，掃描 `pic/tests/09/` 產生 `index.html`（按書、新版／舊版 v1／rejected、版型分組，可勾選 OK 並複製清單）與 `INDEX.md`（GitHub 上可看）。圖卡因過於抽象暫停生成，待使用者確認新的圖卡主圖規則（具體物件或圖解、引線對應部位、步驟小圖具體化）。

## [2026-12-04 15:13] asset | pic 生圖改為「版型／書／版本」資料夾結構
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依使用者決定（先分版型再分書；定稿複製到主倉庫 assets/），新增 `prompts/tools/sort_images.py`，把 `pic/tests/09/` 的 253 個檔案（含提示詞）以 git mv 整理為 `海報｜學習圖卡｜橫幅｜書籤/NN-書名/新版｜舊版｜母圖/`，渾沌知識卡範本、早期實驗合輯、拼圖總覽各自歸位，rejected 維持平放。跑圖腳本仍輸出到 `tests/09/<key>/`，每批跑完重跑本腳本歸位。`make_gallery.py` 改為同樣分組；09 規範、`books/01-chaos.md`、UR-003、pic README 的路徑同步更新。另含重力新版海報 3 張。

## [2026-12-04 18:29] asset | 首批定稿 47 張複製到 assets/；海報加入完整書名；韋伯改具體形象
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：
  - 使用者在選片網頁勾選 47 張（海報 13、學習圖卡 11、橫幅 13、書籤 10），清單存 `prompts/picks/2026-12-04.txt`；新增 `prompts/tools/export_picks.py`，轉 JPEG 複製到 `assets/<posters|cards|covers|bookmarks>/NN-key-圖名-版本.jpg`（v1 舊版、v2 新版），原圖留在 pic。
  - 使用者回饋海報幾乎只有兩字巨字、書名才是重點：`gen_prompts.py` 改為海報 1、6、8 用巨字，海報 2、3 用完整書名當巨字（長書名拆兩行；悖論、渾沌主書名當巨字、副題中號），海報 4、5、7 書名改醒目大號明體，橫幅 1 用完整書名；規則同步寫入 09 規範 A 節。
  - 使用者回饋韋伯一張都不滿意、太抽象跟書無關：`books/06-webb.md` 視覺隱喻庫改為一眼可認的具體形象（M1 六角主鏡與 Y 字支架、M2 深場八道星芒與重力透鏡弧、M3 望遠鏡全身側影、M4 五層遮陽罩、M5 宇宙懸崖、M6 L2 位置圖），原新版三張海報移到 pic `海報/06-韋伯太空望遠鏡/抽象版-2026-12-04/`，新提示詞的海報 1–3 已在 Pro 試跑。
  - 今晚 01:05 悲傷幾何學排程改用新提示詞（含新書名規則）。

## [2026-12-04 18:35] rule | 學習圖卡新舊兩種版式並存；沒選中的圖移到 rejected/未選
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：
  - 使用者決定學習圖卡可用新版（三張多文字卡 card-k1..3）或舊版（單概念三格卡 card-N），依書選用，不硬套新版；寫入 09 規範 B 節，`sort_images.py` 依檔名把圖卡分到新版／舊版資料夾，同名重跑加 -r2 不覆蓋。TD-005 同步更新。
  - 使用者要求否決的圖不要和新圖放一起：新增 `prompts/tools/reject_unpicked.py`，把選片網頁上看過但沒選的 155 張（連同提示詞檔）移到 pic `rejected/未選/<版型>/<書>/<版本>/`，母圖與範本不動；韋伯抽象版三張也移入。看過清單存 `prompts/picks/2026-12-04-reviewed.txt`。`make_gallery.py` 與選片網頁不再列出未選的圖。

## [2026-12-04 20:22] skill | 新增 book-analysis 單書流程技能；圖卡加入分格講解與階梯步驟排版
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：
  - 依使用者要求（比照教授做法把寫 md 做成 skill 流程），新增 `.agents/skills/book-analysis/`（SKILL.md 與 template.md）及 `.claude/skills/book-analysis/` 轉介檔：建檔、查資料、寫六節 md、自我檢查、產生提示詞、生圖、核對分類、選片匯出、記錄提交。納入「具體優先」「換書測試」「先用 Plus」等今日回饋。
  - `gen_prompts.py`：支援舊版單概念三格卡（第四節「### 概念 N｜舊版：…」，可指定主圖 M 代號）；新增「分格講解」骨架（比照 K-02，文字為主、每格配照內容畫的小示意圖、沒有大型主圖）；「拆步驟」改為 K-04 階梯式，每步配自己的示意圖。使用者指出悖論卡 1 中央的線束與內容無關、是硬套，示意圖一律要畫出文字說的東西本身。
  - 悖論、重力簡史新版圖卡暫停（已出悖論 card-k1 一張），內文待依新排版重寫。新增 TD-006：第一階段先湊齊版型 × 學科 4 × 4 參考圖庫，之後才寫通用提示詞（第二階段）。

## [2026-12-04 20:39] init | 新增 NO.09–16 八本書的分析 md，擴充參考圖候選
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：
  - 為了湊齊 TD-006 參考圖庫並避免每個學科只來自一本書，依使用者給的書單（標 @ 的八本）照 book-analysis 流程新增分析 md：09 從永恆到此刻（物理）、10 大圖景（哲學）、11 微積分的力量與 12 幾何學的力量（數學）、13 愛情劊子手與 14 活下去的理由（心理學）、15 自深深處與 16 道林・格雷的畫像（哲學）。
  - 視覺隱喻庫一律以書中具體物件或圖解為主（切開的圓、吸管、三封未拆的信、懸崖、牢房高窗、會老去的畫等）；圖卡依內容選講原理、分格講解或舊版單概念卡。
  - 使用者筆記把《幾何學的力量》寫成 Strogatz 著，實際作者是 Jordan Ellenberg，已在 md 註明。譯者與部分出版社尚未取得。
  - `books/reading-list.md`、`sort_images.py`、`export_picks.py` 加入八本書；生圖排程 64 張（每本海報 1–3、圖卡 2、橫幅 2、書籤 1），先用 Plus。

## [2026-12-04 20:43] init | 新增 NO.17 錯把妻子當帽子；第二批生圖改依「好不好做」與缺口排序
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：
  - 使用者說明書單上的 @ 是「真正買了」的備忘錄記號，不是指定；希望 Claude 先挑比較好做（畫面具體）的書。重新評估後，NO.10 大圖景最抽象，從第二批生圖移除（第一批已排的照跑）；改新增 `books/17-hat.md`（Oliver Sacks《錯把妻子當帽子》，心理學），以帽子與頭、只剩右半邊的盤子、停住的鐘面等病例畫面為主。
  - TD-006 完成條件更正為每個版型 × 學科各 5 張 OK；第二批 53 張依缺口排序（數學橫幅書籤、哲學海報圖卡書籤、心理學圖卡書籤橫幅、物理圖卡），插入錯把妻子當帽子 8 張。

## [2026-12-05 09:58] init | 新增 NO.18 七堂極簡物理課、NO.19 物理學的進化，補物理缺口
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：
  - 核對 inbox 11 張新圖（09–16 的橫幅、圖卡、書籤），文字全部正確，已分類、上選片網頁並提交 pic。統計後物理各格只有 0–1 張候選（書 09–17 中只有從永恆到此刻是物理書）。
  - 依使用者購書清單自行挑選最好畫的兩本物理書，照 book-analysis 流程新增 `books/18-lessons.md`（Carlo Rovelli，主圖為改寫中的宇宙地圖、空間顆粒網、黑洞的熱）與 `books/19-evolution.md`（Einstein、Infeld，主圖為磁鐵力線、打不開的錶、落下的電梯、奧斯特磁針、繞射條紋）。物理學的進化的「場」與線場畫法本身一致，最容易畫出書的辨識度。
  - `books/reading-list.md`、`sort_images.py`、`export_picks.py` 加入兩本書；兩本各 20 張提示詞（海報 8、圖卡 3、橫幅 6、書籤 3），排入生圖佇列，書籤與圖卡優先（TD-006）。

## [2026-12-05 11:48] init | 新增 NO.20 從一到無窮大，第三本物理書
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：
  - 使用者指正：海報有巨字與完整書名兩種風格，巨字和別本書重複不能當作不選一本書的理由。改為加做《從一到無窮大》（George Gamow，暴永寧譯，科學出版社），新增 `books/20-infinity.md`，主圖為莫比烏斯帶、一一配對的兩排點、棋盤上的麥粒、下降的樓梯、醉漢走路；巨字「無窮」，書名拆行「從一到／無窮大」。
  - `books/reading-list.md`、`sort_images.py`、`export_picks.py` 加入此書；產生 20 張提示詞，與 NO.18、NO.19 交錯排入物理佇列，書籤與圖卡優先（TD-006）。

## [2026-12-05 15:01] asset | 核對並分類 66 張新圖，3 張文字錯誤移入 rejected，選片網頁更新
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：逐字核對收件匣 69 張新圖（書 07、09-20 的海報、圖卡、橫幅、書籤）。3 張移入 pic/tests/09/rejected/：hat bookmarks-1（作者重複）、evolution bookmarks-1（作者重複）、infinity bookmarks-2（英文書名錯）。其餘 66 張以 sort_images.py 分類，選片網頁更新到 189 張（Version 7，補上 NO.18-20 的學科色）。pic 提交 2ae41b0。文字正確但畫風漂移、留給使用者判斷：grief poster-8 與 banner-5（柔光）、grief banner-6（投影）、dorian card-k2（寫實人像）、profundis banner-3（線框人形）。候選數（含舊書）：每格都在 8 張以上，物理圖卡與橫幅最少（各 8）。TD-006 繼續進行。

## [2026-12-05 20:13] asset | 第二次選片：匯出 117 張選中圖，66 張未選移入 rejected/未選
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：讀取選片網頁 db `picks` 共 117 張，以 `export_picks.py` 新匯出 70 張到 `assets/`（其餘先前已匯出）；以 `reject_unpicked.py` 將選片網頁上 189 張中看過未選的 66 張移到 pic `tests/09/rejected/未選/`（pic 提交 c91a347）。各格選中數（物理／數學／心理／哲學）：海報 7/7/7/13、圖卡 5/8/10/6、橫幅 7/8/8/8、書籤 9/3/5/6；僅數學書籤未達 5 張，已記入 TD-006 進度。

## [2026-12-05 20:18] init | 新增總書單 books/all-books.md
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者要求建立 `books/all-books.md`，依學科記錄所有藏書（2026-12-05 使用者貼的書單加上 `reading-list.md` 既有 20 本，共 29 本），保留書單的 @ 標記，並以編號對應已做圖的書。數學目前 4 本，其中《微積分的人生哲學》尚未做圖。

## [2026-12-05 20:19] update | 總書單依訂單截圖補齊，數學增為 8 本
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者 15 張拼多多訂單截圖更新 `books/all-books.md`，新增 24 本（數學 4 本：數學之美、數學與生活、龐加萊猜想、機器學習的數學基礎），共 53 本；「@」欄改為「已買」，有訂單或 @ 標記者標「是」。

## [2026-12-05 20:28] init | 新增數學書 NO.21 龐加萊猜想、NO.22 微積分的人生哲學
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：為補數學書籤（目前 3 張，差 2 張），從總書單挑兩本畫面具體的數學書寫分析 md：`books/21-poincare.md`（春日真人，繩圈繞宇宙、球與甜甜圈、里奇流、瓶頸手術）、`books/22-friendship.md`（Steven Strogatz，三十年的信、追逐曲線、疊出方波）；加入 `reading-list.md`、`all-books.md` 與 `sort_images.py`、`export_picks.py` 的 BOOKS 對照；`gen_prompts.py` 產生兩本各 25 份提示詞。另補存第二次選片清單 `prompts/picks/2026-12-05.txt` 與 `2026-12-05-reviewed.txt`。

## [2026-12-05 20:30] update | 總書單補齊作者，新增微積分寶刀兩冊與普林斯頓微積分讀本
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：以 Google AI 模式（CDP 9334）查證 `books/all-books.md` 所有「待補」作者與部分書名（在生命最深處與人相遇：Ruthellen Josselson；瘋癲羅曼史：Frank Tallis；心智：E. Bruce Goldstein；虛無：Jeremy Webb 編；圖解機器學習：山口達輝、松田洋之；頓悟時刻：Gabor Csepregi）；依使用者口述新增數學書《微積分寶刀》兩冊（Colin Adams 等）與《普林斯頓微積分讀本》（Adrian Banner），數學共 10 筆。

## [2026-12-05 20:32] init | 新增數學書 NO.23 數學之美；總書單移除已買欄
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者要求寫 `books/23-beauty.md`（吳軍，目錄與題材經 Google AI 模式查證：羅塞塔石碑、PageRank 投票網、維特比網格、托勒密本輪、新聞夾角），加入 `reading-list.md`、`all-books.md` 與兩個腳本的 BOOKS 對照，產生 25 份提示詞。使用者說 @ 只是打字習慣，`all-books.md` 移除「已買」欄。

## [2026-12-05 22:33] asset | 核對 56 張物理新圖，8 張文字錯誤移入 rejected；佇列改為數學書籤優先
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：逐字核對 NO.18–20 新圖 56 張，8 張移到 `rejected/`（lessons 海報 3 印出「明體」；evolution 海報 2、4 作者重複；infinity 海報 1 英文書名少一點、橫幅 2 書名重複、書籤 1 書名多字且作者重複、書籤 2 英文少一點且編號重複、圖卡 k2 缺「間」字），其餘分類並上架選片網頁（Version 8，新增 47 張；pic 提交 ae934f4）。經使用者同意停掉 q13 佇列，改跑 q14：NO.21–23 書籤 9 份優先，q13 剩餘工作接後。Pro 本週已達 75%，之後只用 Plus。

## [2026-12-06 01:12] asset | 第三次選片：匯出 25 張；選片網頁修正同名新圖顯示舊縮圖
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：
  - 選片網頁依使用者要求分成「新圖」與「以前看過」兩區（build.py 依 seen.json 標記新圖）。
  - 讀取 db `picks` 共 142 張，以 `export_picks.py` 新匯出 25 張（NO.18–20）；22 張看過未選移到 pic `rejected/未選/`。清單存 `prompts/picks/2026-12-06.txt` 與 `2026-12-06-reviewed.txt`。
  - 發現錯誤：23 張重新生成的圖與已退件的舊圖同檔名，選片網頁沿用舊縮圖，使用者看到的是舊圖。build.py 改為原圖較新時重做縮圖，這 23 張改列為新圖，不算看過。
  - 逐字核對這 23 張與收件匣 5 張書籤，8 張移到 `rejected/`：calculus 海報 4、shape 海報 4、hat 海報 2 作者重複；profundis 圖卡 1 印出 FOOTER；hat 橫幅 2 巨字重複；executioner 書籤 2 英文拼錯；hat 書籤 2 英文亂碼；evolution 書籤 1 書名與作者重複。其餘 20 張（含 NO.21、22 書籤 4 張）上選片網頁（Version 10）。pic 提交 84a0b8e。
  - 各格選中數（物理／數學／心理／哲學）：海報 18/7/7/13、圖卡 11/8/10/6、橫幅 15/8/8/8、書籤 9/3/5/6。TD-006 進度更新。

## [2026-12-06 10:56] asset | 第四次選片：匯出 8 張，16 格全部湊滿 5 張
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：使用者看完新圖區 20 張，選中 8 張（數學書籤 NO.21、22 各 1 張，NO.14、16、19 書籤，NO.11、12 橫幅 5，NO.12 海報 5），已匯出到 assets/；沒選的 12 張移到 pic rejected/未選。清單見 prompts/picks/2026-12-06b.txt 與 2026-12-06b-reviewed.txt。數學書籤由 3 張補到 5 張，16 格全部達標（TD-006 進度已更新，尚待指定參考圖）。
- **工具修正**：reject_unpicked.py 遇到未選資料夾已有同名舊圖時會中止，改成在檔名後加「-第N次」。選片網頁的「看過」改成記錄每張圖看過時的檔案版本，同名重新生成的圖會算新圖（原本以路徑判斷，3 張重生的書籤被誤當成看過）。
- **新圖核對**：佇列生出 10 張（NO.23 書籤 1–3、NO.22 書籤 3、NO.20 書籤 1–2 與橫幅 5、NO.18 橫幅 5–6、NO.19 書籤 1），逐字核對後退回 1 張（物理學的進化書籤 1，第三張作者名印兩次），其餘 9 張已上選片網頁新圖區。

## [2026-12-06 11:43] asset | 第五次選片：匯出 7 張，新圖區清空
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：使用者看完新圖區 9 張，選中 7 張（NO.20 書籤 1、2 與橫幅 5，NO.23 書籤 1、3，NO.18 橫幅 5、6），已匯出到 assets/；沒選的 2 張（NO.22 書籤 3、NO.23 書籤 2）移到 pic rejected/未選。清單見 prompts/picks/2026-12-06c.txt 與 2026-12-06c-reviewed.txt。各格張數（物理／數學／心理／哲學）：海報 18/8/7/13、圖卡 11/8/10/6、橫幅 18/10/8/8、書籤 12/7/6/7。TD-006 進度已更新，下一步指定參考圖。

## [2026-12-06 12:30] asset | 參考圖確認：取消 2 張，參考圖庫定為 155 張
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：選片網頁（Version 13）新增「確認參考圖」檢視，已選的圖依學科 > 圖片類型排列，可逐張取消（db 集合 `cancels`）。使用者取消 2 張（NO.06 海報 1、NO.11 橫幅 6）：原圖移到 pic rejected/未選，assets/ 的兩個複本移除；新清單 prompts/picks/2026-12-06d.txt（155 張）。各格張數（物理／數學／心理／哲學）：海報 17/8/7/13、圖卡 11/8/10/6、橫幅 18/9/8/8、書籤 12/7/6/7。使用者決定：參考圖分「學科 > 圖片類型」兩層、每種類型放多張，不是每格一張；同學科試附的小量實測不做。TD-006 完成並刪除。另依使用者決定登記 TD-007（單書 md 只寫內容素材、不寫畫法），TD-002 補上通用提示詞的兩層結構。舊對話留下的生圖佇列與 AI Mode Plus 迴圈經使用者同意已停止。

## [2026-12-06 12:45] skill | 單書流程改為只寫內容素材，改寫 NO.01 為樣本
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依使用者決定（單書 md 寫明畫法等於手寫提示詞，不合作業本意），改寫 .agents/skills/book-analysis/SKILL.md 與 template.md：第一階段改為上網查資料、只寫可以做成圖的內容；第二節改為「可畫成圖的素材」（代號、素材、書中脈絡、章節、種類，只寫事實不寫畫法），第四節改為「知識內容」（只留要印的文字，不寫版位與顏色），第五節 yaml 拿掉 motifs 與顏色、改用 subject 與 theme，新增禁用詞檢查指令；風格、構圖、顏色全部歸通用提示詞（TD-002）。舊 gen_prompts.py 已不適用，留待 TD-002 改寫。books/01-chaos.md 照新格式改寫：補 M6 利布沙伯液氦實驗，人名統一為勞倫茲，刪除第七節舊版成品與「不要用」（使用者決定）。TD-007 進度已更新，剩 02–23。

## [2026-12-06 13:01] books | 單書 md 改為 yaml 加四節，全部藏書填入閱讀狀態
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依使用者回饋重整單書 md 架構（template.md、SKILL.md、books/01-chaos.md）：書目、學科與學科顏色、閱讀狀態與圖上的標題字集中在開頭 yaml，正文剩「這本書在講什麼／可畫成圖的素材／學習圖卡內文／資料來源」四節；刪除原「文字素材」節（與 yaml 重複）、修改歷史與檔案路徑（SKILL 新增規則：md 只寫現在的內容）。新增閱讀狀態網頁 https://claude.ai/artifact/486CHzMP9TsxvUGuB6XZrt（db 集合 status），使用者標記後同步：books/all-books.md 新增「狀態」欄（55 本，讀過 29 本）；萊特曼宇宙三部曲拆成三本、微積分寶刀拆成兩本（使用者要求）；reading-list.md 與 12 本已做圖的 md（NO.01 02 03 05 07 13 15 17 18 20 22 23）改為 READ 並刪除「尚未讀完全書」引言。TD-007 進度已更新。

## [2026-12-06 13:07] books | 舊版單書 md 封存，正式產出改為各學科一本
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依使用者決定（這次是正式產出，不需要很多書，各學科挑一本測試 Skill），把 books/02–23 的舊版 md 移到 books/archive/ 並加 README 說明；選定物理 01 渾沌（已完成）、數學 07 悲傷幾何學、心理學 17 錯把妻子當帽子、哲學 15 自深深處，四本都是使用者讀過的書。SKILL.md 步驟二補一條：重寫封存的書可以舊 md 為底，但只取事實與圖卡文字。TD-007 完成條件改為四本書。

## [2026-12-06 13:12] books | 照新版 Skill 重寫數學、心理、哲學各一本
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：照 book-analysis Skill 步驟二到四重寫 books/07-grief.md、books/17-hat.md、books/15-profundis.md（以 books/archive/ 舊 md 為底，舊的畫法描述一律不取）。補查：07 加入作者把對父親的悲傷投影到「幫助他人」、Scruffy 患貓白血病五年、蕨葉與山的放大（Psyche 文章、出版社訪談）；17 譯者為中信出版社孫秀惠（舊版黃文濤），章名與圖卡病例名改為孫秀惠譯本（迷航水手、靈魂與軀體分家了、左邊怎麼不見了、鬼靈精怪的小雷、數字天才寶一對），素材改為 P 博士的手套、吉米與鏡子、S 太太的盤子等病例細節；15 譯者為湖南文藝出版社博集天卷版梁永安，新增克拉珀姆交匯站月台、藍色公文紙 80 頁手稿、交給羅斯的手稿等素材（Google AI 模式查證）。三本都通過步驟四禁用詞檢查（命中處為內容本身：左側忽略、藍色公文紙）。Skill 與 template 的素材種類加上「文字」。TD-007 進度已更新。

## [2026-12-06 13:22] prompt | 通用提示詞改寫為學科 > 圖片類型，附 155 張參考圖庫
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：prompts/system-instructions.md 整份改寫為全系列唯一的通用提示詞（舊版 Risograph、米白紙底的內容由實際成品的線場風格取代，沿用 prompts/experiments/09 已驗證的線場、色彩、字體與版型骨架）。結構：一、共通風格；二、海報、學習圖卡、橫幅、書籤骨架（學習圖卡依單書 md 的原理、步驟、圖鑑、三階段四種形式）；三、物理、數學、心理學、哲學各自的學科傾向與四種圖片類型的排版差異（看過四個學科的成品縮圖後歸納）；四、參考圖只學線條、字級與咬合，主角一律來自單書 md；五、生成流程。文末參考圖庫依學科 > 圖片類型列出 prompts/picks/2026-12-06d.txt 的 155 張成品，每次生圖挑 1–2 張同學科同類型附上。另依使用者要求登記 TD-008（各學科再挑一本書驗證泛化能力）。TD-002 進度已更新。

## [2026-12-06 13:28] rule | AGENTS.md 色彩預算改為純白底
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：經使用者確認，AGENTS.md 第二章色彩預算由「65% 未漂白棉紙白 #EFECE6 / 25% 炭墨黑 #171717」改為「65% 純白 #FFFFFF / 25% 純黑 #0A0A0A」，與通用提示詞及使用者選中的 155 張成品一致。

## [2026-12-06 13:41] asset | 通用提示詞第一次實測：07 海報（AI 模式，不附參考圖）
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依交接下一步實測通用提示詞。Gemini 網頁版 Plus（9333）的 Hydrogen 額度用完（13:57 重設），依使用者指示改試 AI 模式；AI 模式 Plus（9336）今日生圖已達上限（20:55 重設），改用 AI 模式 9334（4 Hydrogen）。照 AI 模式通道規則不附參考圖，送通用提示詞「指示」區塊加 books/07-grief.md 全文，要求海報 2:3。產出一張 848x1264，存 pic/tests/通用提示詞/（含送出的提示詞）。逐字核對：中文書名、提問、NO.07 STATUS: READ 正確；巨字多一個「傷」、英文書名拼錯並重複、作者重複，未通過。風格與參考圖庫大致一致，但線場有交叉網格與折角。問題登記 UR-004，通用提示詞尚未修改。

## [2026-12-06 13:47] prompt | 參考圖改為附同學科同類型全部；07 海報附 8 張通過核對
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：使用者指出參考圖庫已按學科 > 圖片類型分類，AI 模式照抄附圖的問題出在跨學科附圖，並指示同學科同類型有幾張就附幾張，否則會被少數幾張限制。在 AI 模式 9334 用同一份提示詞重測 07 海報：附數學海報 2 張（11-calculus-2、12-shape-5）時漏英文書名、多出 md 沒有的「微小分形」、刻度重複，版面接近 11-calculus-2；附數學海報全部 8 張時文字全對，主角畫出 M2 加 M3（上層斷層大，投影到下層後變小），線場沒有交叉格線，但輸出 896x1200 為 3:4，不是 2:3。prompts/system-instructions.md 使用說明、角色段與參考圖庫說明改為附同學科同類型全部參考圖，並註明不可跨學科跨類型附圖、兩個通道都可用。三張圖與當次提示詞存 pic/tests/通用提示詞/（附 README 比較表）。UR-004 追加處理紀錄（仍為 open），TD-002 進度已更新。

## [2026-12-06 13:55] asset | 07 四種圖片類型實測完成（附同學科同類型全部參考圖）
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依使用者指示只測 07，補齊學習圖卡、橫幅、書籤，各附數學該類型全部參考圖（8、9、7 張），AI 模式 9334。逐字核對：學習圖卡（知識 1 原理）文字全對，只少了「補充資料」小標，投影平面畫成方格；橫幅英文書名前多印一行「Geometry of Grief:」；書籤巨字印成「悲悲」，藍線約 10 條超過預算。比例：橫幅 1376x768、書籤 768x1376 正確；海報與圖卡都是 896x1200（海報應為 2:3）。四種類型的主角都選 M2、M3（斷層與投影）。圖與提示詞存 pic/tests/通用提示詞/，README 比較表已更新；UR-004 追加處理紀錄，仍為 open。

## [2026-12-06 15:07] prompt | 書籤改為單張 1:3，依參考圖重寫書籤骨架
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：使用者指出書籤參考圖不是 9:16，要求依參考圖重新規劃、不沿用舊提示詞，並先試單張 1:3。查核 155 張參考圖比例：海報 2:3、學習圖卡 3:4、橫幅 16:9 正確；書籤 32 張全為一張畫布並排三張 1:3。AI 模式比例測試：寫明「直長 1:3（寬 1、高 3）」回 592x1792。看過數學、物理、心理學、哲學的書籤參考圖後，重寫 prompts/system-instructions.md 第二節 D（單張 1:3、細黑框、頁尾、三種版式、書名只印 split 主書名、學科色一個小元素、主角取自單書 md）與四個學科的書籤描述，使用說明補上書籤比例寫法與附圖方式。新增 prompts/tools/cut_bookmark_strips.py（sips 加純 Python，把三聯圖切成單條）。21 張單條一次附上在 AI 模式逾時，改附 7 張三聯圖。07 三種版式各生一張：都是 592x1792、文字全對，版式 2 書名讀序不清。結果存 pic/tests/通用提示詞/。登記 UR-005（fixed）。

## [2026-12-06 15:15] update | 整理專案：刪除舊 md、舊選片清單、舊腳本與不用的圖
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依使用者指示整理專案，刪除清單經使用者勾選確認（git rm，歷史保留）。主倉庫：books/archive/（22 本舊格式 md 與 README）；prompts/picks/ 只留 2026-12-06d.txt（155 張定稿清單），刪其餘 10 份；prompts/tools/gen_prompts.py（依舊 md 格式，已不能用）；assets/ 裡不在參考圖庫的 4 張舊渾沌成品（01-chaos-poster、card、banner、bookmark）。pic 倉庫：tests/09/rejected/（309 張文字錯誤與沒選中的圖）、candidates/（3 張早期渾沌候選），pic/tests 由 599 MB 降為 237 MB。保留 prompts/experiments/（步驟三製作流程說明要用）、pic/references/ 與 tests/09 其餘資料夾。同步修改引用：book-analysis Skill 刪去以封存 md 為底的說明，TD-007 註明舊 md 已刪除，UR-002 改為 wontfix（圖已刪除），pic/README 刪去 candidates 一列。

## [2026-12-06 15:17] update | 進入正式階段：pic/tests/通用提示詞/ 改名為 pic/正式/
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：使用者表示專案已進入正式階段，測試資料夾應改名。pic 倉庫 tests/通用提示詞/ 改名為 正式/（07 四種圖片類型的輸出與提示詞），pic/README 新增 正式/ 一列並註明 tests/ 為正式階段之前的歷史紀錄；正式/README 改標題。docs/issues.md 中 UR-004、UR-005 的圖片路徑改為 pic/正式/。

## [2026-12-06 15:17] update | 刪除 TD-005（舊流程重生八本書圖片）
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：經使用者同意放棄並刪除 TD-005（依八本書舊分析 md 與 gen_prompts.py 重生全部圖片）；此流程已由「單書內容 md 加通用提示詞加同學科同類型全部參考圖」取代，gen_prompts.py 也已刪除。

## [2026-12-06 15:18] update | pic/正式/ 改名為 pic/formal/
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依使用者指示資料夾名稱不用中文，pic 倉庫 正式/ 改名為 formal/；pic/README 與 docs/issues.md 中 UR-004、UR-005 的路徑同步改為 pic/formal/。

## [2026-12-06 15:24] docs | 整理專案架構：書單合併、製作流程說明、pic 歸檔
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5
- **具體變更**：依使用者同意的六項整理建議執行。一、books/reading-list.md 併入 books/all-books.md（新增英文書名欄，23 本有編號的書補上英文書名），刪除 reading-list.md，book-analysis Skill、git-sync-guardian 範例與閱讀狀態記憶改指 all-books.md。二、新增 docs/process.md（作業步驟三製作流程說明初稿：作業要求與題目、Agent 組成、下指令方式、階段 A–F 修正過程、漂移對照表、目前狀態），收進原 docs/discussion-notes.md 與 prompts/experiments/01–09 的重點後刪除兩者。三、登記 TD-009（正式階段生圖腳本取代舊的四支選片工具，排在四本書正式生圖時做）。四、刪除 prompts/picks/2026-12-06d.txt（與通用提示詞文末清單重複），通用提示詞與 TD-002 引用同步。五、README 縮成短總覽，目錄架構只寫在 AGENTS.md，AGENTS.md 目錄表依現況重寫。六、pic 倉庫 tests/09 移到 archive/tests-09、references 移到 archive/references，pic 第一層只剩 formal/ 與 archive/；四支舊腳本、book-analysis Skill 與 pic/README 的路徑同步更新。

## [2026-12-06 16:47] asset | 01 渾沌四種圖片類型正式生圖（每類附 9 張物理參考圖）
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：以通用提示詞加 `books/01-chaos.md` 全文，經 AI 模式 9334 生成海報、學習圖卡（知識 1）、橫幅與三種版式 1:3 書籤，輸出與提示詞存於 `pic/formal/01-chaos-*`，結果表追加於 `pic/formal/README.md`。附 17 張海報參考圖時上傳卡在約 10 張，使用者決定先暫時每類只附 9 張（各書平均挑選）。核對結果：學習圖卡、橫幅、書籤版式 2 與 3 文字全對；海報作者與刻度重複；書籤版式 1 書名漏「開創一門新科學」；四張主角都是勞倫茲吸子，線條交叉明顯。

## [2026-12-07 09:25] asset | 17 錯把妻子當帽子四種圖片類型正式生圖
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：以通用提示詞加 `books/17-hat.md` 全文，經 AI 模式 9334 生成海報、學習圖卡（知識 1）、橫幅與三種版式 1:3 書籤，輸出存於 `pic/formal/17-hat-*`，結果表追加於 `pic/formal/README.md`。海報、橫幅、書籤附心理學該類型全部參考圖，學習圖卡 10 張附 9 張。核對結果：橫幅、書籤版式 1 與 2 文字全對；海報刻度 04 重複；學習圖卡副標重複、多出 md 沒有的字；書籤版式 3「錯把妻」重複一欄；手、帽子、手套常帶外輪廓線。另把 01 與 17 結果做成 claude.ai 展示網頁供使用者檢視。

## [2026-12-07 11:11] asset | 15 自深深處四種圖片類型正式生圖
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：以通用提示詞加 `books/15-profundis.md` 全文，經 AI 模式 9334 生成海報、學習圖卡（知識 1）、橫幅與三種版式 1:3 書籤，輸出存於 `pic/formal/15-profundis-*`，結果表追加於 `pic/formal/README.md`。海報 13 張附 9 張，其餘類型附全部參考圖。核對結果：海報、橫幅、書籤版式 1 與 2 文字全對；學習圖卡要點 04 漏「是」並多出 md 沒有的字；書籤版式 3 巨字漏一個「深」；透視空間線條交叉。展示網頁加入 15。四本正式生圖完成。

## [2026-12-07 11:37] update | process.md 補上四本正式生圖結果
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：`docs/process.md` 新增「階段 G：四本書正式生圖」（四本結果表，24 張中 16 張文字全對、風格一致性、仍有的漂移）；第二節下指令方式補上附圖超過約 10 張時暫時只附 9 張；第四節對照表補三列；第五節更新已完成、下一步與已知限制。使用者看過四本圖後決定保留現有成品，不重生。

## [2026-12-07 17:21] update | 新增 Google Flow 生圖通道並以 NO.15 試生兩張
- **執行代理**：Claude Code（桌面版）
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者要求，為 Google Flow（flow.google.com）開專用 Chrome（控制埠 9337，Pro 帳號，使用者自行登入），寫出 `flow.js`（新專案、選模型與比例、附參考圖、生圖、下載）並登記進子代理 Skill。以 NO.15 試生海報（Nano Banana 2.1，真 2:3，只錯刻度）與學習圖卡（Nano Banana Pro，只多印一次「重生」），成品與提示詞放 `pic/formal/`，核對結果記在 `pic/formal/README.md`。

## [2026-12-07 21:59] asset | Google Flow 生成四本書正式圖一輪並建立 pic/flow/
- **執行代理**：Claude Code
- **模型版本**：Claude Opus 5.5（claude-opus-5-5）
- **具體變更**：依使用者要求在私有圖片倉庫新增 `pic/flow/`，收 Google Flow（Pro 帳號，專用 Chrome 9337）生成的正式圖，與 `pic/formal/`（AI 模式）分開；先前放在 `formal/` 的兩張 Flow 試生圖移入。NO.01、NO.07、NO.17、NO.15 共生成 23 張，每張附同學科、同圖片類型的全部定稿當參考圖（使用者指示「能放多少就放多少」）。海報、圖卡、橫幅用 Nano Banana Pro，Pro 一次收過 18 張參考圖；書籤（1:4）用 Nano Banana 2.1，因為 Flow 的 Pro 不支援 1:4，而 2.1 每次最多 10 張參考圖。逐字核對：12 張書籤與 4 張橫幅文字全對，NO.07 圖卡全對；海報常錯在刻度重複或多印中文作者名，圖卡偶有重複或漏字。結果寫在 `pic/flow/README.md`，另做 AI 模式與 Flow 並排的對照網頁。NO.17、NO.15 的 Pro 版海報未生：約 21:40 起 Flow 模型選單不再出現 Pro，待恢復後補生。`AGENTS.md` 的 `pic/` 列補上 `formal/`、`flow/` 說明。

## [2026-12-08 11:31] update | 製作流程說明補上 Google Flow 對照與書籤 1:4
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：`docs/process.md` 新增階段 H「換通道 Google Flow 重生同一批圖」：AI 模式與 Flow 各類型文字全對張數對照（16/24 對 17/22，Flow 書籤 12/12、橫幅 4/4），以及觀察（海報與圖卡的錯誤型態兩通道相同，要靠 UR-004 修提示詞）；第一節、第五節同步更新狀態與已知限制。使用者同意 Flow 通道的書籤以 1:4 為準（Flow 沒有 1:3），通用提示詞的 1:3 不變。

## [2026-12-08 11:52] asset | 即夢 Seedream 5.5 試生 NO.07 海報；Codex 無法生圖
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者要求試其他生圖平台。Codex（ChatGPT 免費帳號）沒有內建生圖工具，未生成，記入派工 Skill `status.md`。即夢開專用 Chrome 9338 由使用者登入，以 Seedream 5.5、2:3、附數學海報全部 8 張參考圖生成 NO.07 海報一張（扣 4 積分），存於私有圖片倉庫 `pic/jimeng/`。即夢提示詞上限 5000 字，只保留與海報相關的段落。核對：主要文字全對，刻度重複、多印素材代號 M2、M3；真 2:3。`AGENTS.md` 目錄說明補上 `pic/jimeng/`。

## [2026-12-08 12:01] prompt | 海報不再印 01、02、03 刻度
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者指示，`prompts/system-instructions.md` 海報骨架的文字清單拿掉「兩位數刻度（01、02……）」，改寫「海報不需要 01、02、03 這類刻度或代號」；物理海報的微字層同步拿掉「座標刻度」，只留方程式。原因：AI 模式、Flow、即夢三個通道的海報最常見的錯誤都是刻度重複，即夢另多印素材代號 M2、M3。參考圖不修改；學習圖卡的編號不受影響。尚未生圖驗證。

## [2026-12-08 12:35] asset | 即夢重生四本書海報，驗證不印刻度
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者指示，用改過的通用提示詞（海報不印 01、02、03 刻度）在即夢 Seedream 5.5 重生 NO.01、07、17、15 海報各一張（共扣 16 積分），存於 `pic/jimeng/`。即夢參考圖上限 10 張，物理、哲學各挑 10 張。結果：四張都沒有刻度；文字全對 1 / 4，其餘為 NO.07 漏英文副標、NO.17 頁尾印兩次且一次誤為 UNREAD、NO.15 多印 md 引文。使用者已自行關閉 AI 生成浮水印。

## [2026-12-08 14:12] asset | AI 模式重生四本書海報與 1:4 書籤
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者指示，以 AI 模式 Plus 帳號（9336）與改過的通用提示詞重生 NO.01、07、17、15 海報，並試生 1:4 書籤（四本各三種版式，共 12 張），存於 `pic/formal/`（檔名 `poster2`、`bookmark4`）。海報四張都沒有刻度，文字全對 3 / 4，輸出仍為 3:4；書籤為真 1:4（512x2064），文字全對 10 / 12，錯誤在 NO.01（作者印中文、巨字多一字）。核對表見 `pic/formal/README.md`。

## [2026-12-08 14:16] prompt | 巨字改由 theme 候選中挑選
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者決定，單書 md 的 `theme` 由單一主題字改為 3–4 個巨字候選（每個 1–4 字，字數有長有短，取自書的內容），生圖時由模型依主角與構圖挑一個，或用完整書名；巨字大小不因字數改變，單字也不放大。修改 `prompts/system-instructions.md`（海報、橫幅骨架）、`.agents/skills/book-analysis/SKILL.md` 與 `template.md`，四本書的 `theme` 改為：NO.01 [渾沌, 亂, 吸子, 蝴蝶效應]、NO.07 [悲傷, 失去, 投影, 碎形]、NO.17 [帽子, 手套, 自我, 失認]、NO.15 [深處, 獄, 悲傷, 重生]。尚未生圖驗證。

## [2026-12-08 14:22] asset | 以 theme 候選版提示詞生成四本書海報
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者指示，以 AI 模式 Plus（9336）用 theme 候選版提示詞重生 NO.01、07、17、15 海報（`pic/formal/*-poster3-*`）。模型挑的巨字分別為渾沌、投影、手套、悲傷，會依書換選。文字全對 2 / 4：NO.01 刻度復發並多出亂碼與重複作者；NO.07 巨字印兩次、中文書名順序錯亂。核對表見 `pic/formal/README.md` 第三輪。

## [2026-12-08 14:31] asset | ChatGPT 圖像生成試生 NO.07 海報
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者建議改走 ChatGPT 網頁版生圖（Codex 不能生圖）。開專用 Chrome 9339 由使用者登入（免費方案），以目前通用提示詞（不印刻度、theme 候選）加 NO.07 單書 md 與 8 張數學海報參考圖生成一張，存於 `pic/chatgpt/`。輸出 1024x1536 真 2:3、無浮水印、無刻度；巨字用書名，但中文書名與英文書名都漏副標；線場有灰色殘影。`AGENTS.md` 目錄說明補上 `pic/chatgpt/`。

## [2026-12-08 14:36] asset | NO.01 海報改附不帶刻度的參考圖重跑
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者指示，物理海報參考圖改附 5 張不帶刻度的定稿（17 張中其餘 12 張都有刻度），以 AI 模式重跑 NO.01 海報（`pic/formal/01-chaos-poster3b-aimode-ref5-1.png`）。Plus 帳號（9336）因筆記本清單蓋住上傳鈕而點擊逾時，改走主帳號（9334）。結果無刻度，但 author_en 印兩次、多一行拼錯的「Sciance」。

## [2026-12-08 14:53] update | 圖片倉庫依工具分資料夾：formal/ 改名 aimode/
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者要求，私有圖片倉庫的生成圖一律依工具分資料夾：`pic/formal/`（內容全是 Google AI 模式的圖）改名 `pic/aimode/`，與 `flow/`、`jimeng/`、`chatgpt/` 並列；`pic/README.md` 與各資料夾 README 同步。主倉庫更新引用路徑：`AGENTS.md`、`docs/process.md`、`docs/todo.md`（TD-009）、`git-sync-guardian` 的 `SKILL.md` 與 `safe_commit_push.py` 範例。本日誌與 `docs/issues.md` 既有條目中的 `pic/formal/` 為歷史紀錄，不改寫。

## [2026-12-08 16:13] asset | 新版提示詞全平台補圖：AI 模式圖卡橫幅、Flow v2；各工具資料夾加 rejected/
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者指示「能跑的都先跑，之後再選」。`pic/` 四個工具資料夾各加 `rejected/`（使用者不選的圖之後移入，不刪除）。AI 模式 Plus 補新版學習圖卡與橫幅 8 張（圖卡全對 1 / 4、橫幅 2 / 4）。Flow 以新版提示詞重生 24 張（檔名 `v2`），2:3 選不到 Nano Banana Pro，海報 4 張失敗，其餘 20 張成功（圖卡 1 / 4、橫幅 3 / 4、書籤 10 / 12）。學習圖卡的主要錯誤是自加 md 沒有的字（比例尺、關鍵詞編號、學科英文名、時間軸）。核對表見 `pic/aimode/README.md` 第四輪、`pic/flow/README.md` 第二輪。即夢、ChatGPT 尚未補跑。

## [2026-12-09 00:53] asset | 即夢補新版學習圖卡、橫幅與書籤
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：接手交接後以即夢 Seedream 5.5 補新版圖 19 張：學習圖卡 4 張、橫幅 4 張、書籤 11 張，80 積分用完（缺 NO.15 書籤版式 2）。提示詞由 AI 模式的同類提示詞刪到 5000 字以內。即夢自訂尺寸最窄只到 972x2160（約 1:2.2），書籤做不出 1:4 或 1:3，改以 972x2160 生成並記為通道限制（檔名 `bookmark22`）。核對結果：學習圖卡的要點與案例全對 3 / 4，橫幅文字全對 4 / 4，書籤文字全對 7 / 10；常見錯誤是「渾」印成簡體「浑」與文字重複。下載伺服器常逾時，需在瀏覽器重試。NO.07 書籤版式 3 下載一直逾時，仍留在即夢未核對。核對表見 `pic/jimeng/README.md` 第三輪；TD-010 已更新。

## [2026-12-09 19:02] asset | Flow 海報 v2 改用 Nano Banana 3 補齊；ChatGPT 補圖受附件上限暫停
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者指示各平台缺的自行補。Flow 模型選單的 Nano Banana Pro 已換成 Nano Banana 2.1 與 Nano Banana 3，四本書海報 v2 改用 Nano Banana 3、2:3 生成，四張文字全對（NO.01 仍有小號刻度，NO.17、NO.15 人形帶側臉輪廓），核對表見 `pic/flow/README.md`。AI 模式四種圖片類型皆已齊全，無須補。ChatGPT：完整提示詞約 8,600 字超過送出上限（約 8,200 字），改用即夢的刪減版；之後免費方案達到附件頻率上限，提示 2026-12-10 19:00 後再試，23 張尚未生成，工作檔放在 `~/.cache/unread-read-gpt/`。TD-010 已更新。

## [2026-12-10 16:42] asset | 全平台選圖頁上線，海報選完並移出不要的
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：建立私有選圖網頁「Unread Read 全平台選圖」（https://claude.ai/artifact/95d7YPJDyhWBsKnqtqVMn7），收 `pic/aimode/`、`flow/`、`jimeng/`、`chatgpt/` 根目錄共 128 張圖，依海報、學習圖卡、橫幅、書籤分類，每張可按要或不要（存在網頁資料庫 `choices`）。使用者先選完海報：要 12 張、不要 12 張、未選 4 張。不要的 12 張連同同名提示詞、參考圖清單、回覆檔移入各工具資料夾的 `rejected/`，並在各 `rejected/README.md` 記錄。學習圖卡、橫幅、書籤待選（TD-010）。

## [2026-12-10 18:34] asset | 依選圖結果補圖：悲傷幾何學為主，AI 模式、Flow、即夢
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：使用者選了部分圖並指示補齊保留太少的類型，尤其不滿意悲傷幾何學。先把第二批「不要」的 7 張（含 `ratio-1x3-test.png`）移入各工具的 `rejected/`。補圖改指定未用過的素材（悲傷：M1 故事空間、M4 蕨葉與山、M6 吹開霧、M5 Scruffy），學習圖卡改畫知識 2、知識 3（先前只畫知識 1），渾沌海報只附無刻度參考圖。AI 模式 15 張成功（自深深處知識 3 三次都只回文字）；Flow 改用 Nano Banana 3，16 張文字全對；即夢 80 積分已重置，生 19 張，其中 1 張提示詞只貼進 27 字成為廢圖、積分用完未能重生，下載伺服器逾時，已下載 8 張，其餘在背景重試。選圖網頁新增 39 張並標「新」，原選擇保留。核對表見 `pic/aimode/README.md` 第五輪、`pic/flow/README.md` 第三輪。ChatGPT 附件上限 19:00 解除後補跑（悲傷優先）。

## [2026-12-10 19:12] asset | ChatGPT 補悲傷幾何學 6 張；即夢再下載 7 張
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：19:00 附件上限解除後，ChatGPT 依悲傷優先順序生成 6 張（海報 4、學習圖卡知識 2 與 3），之後參考圖上傳失敗、再度達上限，其餘 23 張待下次。ChatGPT 線條最乾淨，學習圖卡文字全對，海報常漏字（含一張書名漏「傷」）。即夢在瀏覽器重試下載，再取得 7 張（含上一輪的悲傷書籤版式 3），悲傷三張橫幅與帽子知識 2 圖卡仍在重試。選圖網頁再加 13 張（共 161 張，新圖 52 張）。核對表見 `pic/chatgpt/README.md` 第二輪、`pic/jimeng/README.md` 第四輪。

## [2026-12-10 20:39] rule | 參考圖庫整理：移出 6 張，生圖不再附本書自己的參考圖
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：建立私有網頁「Unread Read 參考圖整理」（https://claude.ai/artifact/75GvA6ix2J6xS7pvvEaLvY），列出 `assets/` 全部參考圖，書籤三聯圖以 `cut_bookmark_strips.py` 切成 96 條單張供挑選。使用者按「不留」的 6 張（海報 `03-time-poster-4-v1`、`07-grief-poster-8-v2`、`15-profundis-poster-6-v2`、`17-hat-poster-1-v2`、`20-infinity-poster-7-v2`，學習圖卡 `02-nietzsche-card-5-v1`）從 `assets/` 移出，存於私有倉庫 `pic/archive/removed-refs/`；參考圖庫由 155 張變 149 張。另有一條書籤（`04-paradox-bookmarks-1-v1` 第 3 條）待決定三聯圖的處理方式。依使用者決定新增規則：生圖時只附同學科、同圖片類型、其他書的參考圖，不附正在生圖的這本書自己的圖，避免新圖模仿本書舊圖、限制發想；同步修改 `prompts/system-instructions.md`（使用方式第 3 點、角色、參考圖用法、參考圖庫清單與張數）、`AGENTS.md`、`docs/process.md`、book-analysis Skill。排除本書後只有 NO.05 的心理學海報一張不剩。ChatGPT 待跑清單的參考圖已改為其他書。

## [2026-12-10 21:13] rule | 悖論書籤三聯圖改成兩條單張；心理學不再畫螺旋頭；第五輪不要的圖移出
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：
  - 使用者選擇：`04-paradox-bookmarks-1-v1.jpg` 第 3 條不留，整張切成單條，第 1、2 條存為 `assets/bookmarks/04-paradox-bookmarks-1-v1-s1.jpg`、`-s2.jpg`，原三聯圖移到私有倉庫 `pic/archive/removed-refs/bookmarks/`。參考圖庫 149 → 150 張，同步 `prompts/system-instructions.md` 清單、`AGENTS.md`、`docs/process.md`。
  - `prompts/tools/cut_bookmark_strips.py`：寬不到高六成的圖視為已切好的單條，原樣複製不再切。
  - 使用者已自行刪去通則第 5 條「頭部是一組同心圓或螺旋」；經確認，心理學段落「頭由指紋般的同心螺旋構成」一併刪除。ChatGPT 待跑的提示詞同步改好。
  - 全平台選圖網頁第五輪新標「不要」的 38 張圖連同提示詞移入各工具 `rejected/`（私有倉庫提交 c974b6d）。
  - 使用者決定新圖暫不複製進 `assets/` 當參考圖，等選定作業圖再說。

## [2026-12-10 21:51] asset | 第六輪：AI 模式與 Flow 補帽子海報、渾沌學習圖卡與橫幅
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：
  - 使用者指示即夢先不跑，只用 Flow 與 AI 模式。依保留數量補帽子海報（M2、M3、M4、M5）、渾沌學習圖卡（知識 2、知識 3）與渾沌橫幅（M2、M5），兩平台共 17 張（Flow 帽子 4a 多一張）。依新規則都不附本書自己的參考圖；提示詞用使用者改過的通用提示詞。核對表見 `pic/aimode/README.md` 第六輪、`pic/flow/README.md` 第四輪。文字都正確；主要問題是部分圖學科色偏多、學習圖卡漏「提示」或「補充資料」標籤、AI 模式知識 2 圖卡仍出現黑色標題帶。
  - Flow 下載會被 Chrome 直接存進 `~/Downloads`，`subagent-dispatch` 的 `flow.js` 改成下載失敗時從 Downloads 取最新檔；ChatGPT `gen.js` 改成直接聚焦輸入框（ChatGPT 改版後點擊會被外層擋住）。
  - 全平台選圖網頁更新：移除已丟棄的圖，新圖 17 張標「新」。
  - 即夢重試下載 4 張仍全數逾時；ChatGPT 附件額度要等 2026-12-11 19:00（TD-010）。

## [2026-12-11 19:17] asset | ChatGPT 第三輪：附件上限解除後補 9 張（不附本書參考圖）
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：19:02 依 `~/.cache/unread-read-gpt/order.txt` 接著跑，參考圖只附同學科、同圖片類型的其他書。生 9 張後附件上傳再度失敗（免費方案附件上限），停在 `15-profundis-card3k3`，其餘 14 張待下次解除。新圖存 `pic/chatgpt/`（附提示詞與參考圖清單），`pic/chatgpt/README.md` 加第三輪核對表：文字 9 / 9 無錯字或多字；橫幅常漏 `en` 或 author_en；書籤版式 2、3 未照指定；吹氣側臉兩張有鼻唇輪廓。選圖網頁加入 9 張並標「新」。更新 TD-010。

## [2026-12-12 13:07] update | 其餘 18 本有編號的書照 book-analysis Skill 寫成單書 md
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：依使用者要求「其他書也先寫成 md 再大量跑圖」，新增 `books/` 下 02-nietzsche、03-time、04-paradox、05-freewill、08-gravity、09-eternity、10-bigpicture、11-calculus、12-shape、13-executioner、14-reasons、16-dorian、18-lessons、19-evolution、20-infinity、21-poincare、22-friendship、23-beauty 共 18 份 md（06 韋伯已放棄做圖）。以 git 歷史中的封存舊 md 為底改成新格式：開頭 yaml 加 `theme` 巨字候選與 `split`；第二節素材改成書中真的有的物件、場景、實驗與數字，不寫畫法；第三節學習圖卡去掉版位與小圖說明，21、22、23 補上原理與步驟兩則。簡體版譯者以 Google AI 模式查證（05、08 依書名為臺灣繁體版；16 版本多，待依手上版本補上）。步驟四自我檢查：畫法用語命中的都是內容本身，圖卡每行 12 字以內。更新 TD-008。

## [2026-12-12 14:45] rule | 生圖流程做成專案內的 image-gen Skill
- **執行代理**：Claude Code
- **模型版本**：claude-opus-5-5
- **具體變更**：
  - 依使用者建議，把散在暫存資料夾的生圖腳本整合成 `.agents/skills/image-gen/`（`.claude/skills/image-gen/` 為轉介檔）：`gen.py plan` 從單書 md 排任務（每本書海報 2、學習圖卡每則知識 1、橫幅 1、書籤版式 1–3 各 1，素材輪流分配）；`gen.py run aimode|flow|chatgpt` 組提示詞（通用提示詞指示區塊＋本次任務＋參考圖說明＋單書 md）、附同學科同類型參考圖但排除本書自己的圖、送平台、存進 `pic/<平台>/` 並附提示詞與參考圖清單，已有圖就跳過、可續跑；`build_picker.py` 重建選片網頁縮圖與資料。
  - Flow 已沒有 Nano Banana Pro，海報、圖卡、橫幅改用 Nano Banana 3，書籤仍用 2.1（1:4）。
  - book-analysis Skill 步驟五改為指向 image-gen；`AGENTS.md` 目錄表加一列。更新 TD-009 進度（生圖部分完成，選片後匯出工具待做）。
  - 同時開始用新 Skill 替 18 本書跑圖（每平台 162 張任務），結果另記。
