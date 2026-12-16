---
name: image-gen
description: >-
  Unread-Read 的生圖流程：從單書 md 排出生圖任務，組合通用提示詞與同學科參考圖（不附本書自己的圖），送 Google AI 模式、Google Flow、ChatGPT 批次生圖，存進 pic/<平台>/，再逐字核對、寫核對表、上選片網頁、提交。使用者說「跑圖」「補圖」「大量生圖」，或 book-analysis 走到生圖步驟時使用。
---

# image-gen（單書 md → 批次生圖）

> 前提：這本書的 `books/NN-key.md` 已照 book-analysis Skill 寫好。風格只來自 `prompts/system-instructions.md`；本 Skill 只負責把它和單書 md、參考圖組起來送出去。
>
> 腳本：`.agents/skills/image-gen/scripts/`
> - `gen.py`：排任務（plan）、組提示詞並送平台（run）、列參考圖（refs）。
> - `aimode_grab.js`：從 AI 模式分頁抓圖。
> - `chatgpt_gen.js`：ChatGPT 單張生圖。
> - `build_review.py`：產生「選圖與封面」網頁要發布的檔案（取代舊的 `build_picker.py`）。
> - `apply_review.py`：把網頁上的否決與封面選擇套用到專案。
> - `review/index.html`：「選圖與封面」網頁本身。

---

## 步驟一：排任務

```bash
python3 .agents/skills/image-gen/scripts/gen.py plan 03-time 08-gravity > <暫存>/jobs.tsv
```

- 每本書預設：海報 2 張、學習圖卡（第三節每則知識各一張）、橫幅 1 張、書籤版式 1–3 各一張。可用 `--posters`、`--banners`、`--bookmarks` 調整。
- 素材依第二節 M1、M2…輪流分配，海報、橫幅、書籤各用不同素材。
- `jobs.tsv` 每行是「書、標籤、本次任務」，可以手改（換素材、刪行）再跑。標籤決定檔名：`poster-m1`、`card-k2`、`banner-m3`、`bookmark-L1-m4`。
- 多本書一起跑時，把任務排成「每本書先各一張海報，再各一張學習圖卡……」，額度中途用完時每本書都有圖。

## 步驟二：跑圖

```bash
python3 .agents/skills/image-gen/scripts/gen.py run aimode <暫存>/jobs.tsv > <暫存>/am.log 2>&1 &
python3 .agents/skills/image-gen/scripts/gen.py run flow   <暫存>/jobs.tsv > <暫存>/flow.log 2>&1 &
```

- 三個平台各用自己的 Chrome，可以同時跑。即夢目前暫停（2026-12-10 使用者決定；下載常逾時）。
- 每張圖存 `pic/<平台>/<書>-<標籤>-<平台>-ref<N>-1.png|jpg`，旁邊附 `-prompt.md`（實際送出的提示詞）與 `-refs.txt`（附了哪些參考圖）。
- 同書、同標籤、同平台已有圖就跳過，所以中斷後重下同一行指令會接著跑；核對後移到 `rejected/` 的圖不算，重下指令會補一張。要重生一張：`--only <書-標籤> --redo`，存成 `-r2`、`-r3`。
- 連續 3 次失敗會停下（多半是額度用完），log 最後一行寫 `STOP`。
- `--dry-run` 只組提示詞，寫到 `~/.cache/unread-read-scripts/runs/dry/`，不碰 `pic/`。

### 提示詞怎麼組

`通用提示詞「指示」區塊` ＋ `# 本次任務`（jobs.tsv 那一句）＋ 參考圖說明 ＋ 單書 md。

- **參考圖**：通用提示詞文末「參考圖庫」裡同學科、同圖片類型的圖，**排除這本書自己的圖**（2026-12-10 使用者決定）。排除後一張不剩就不附，提示詞寫「這次不附參考圖」。
- 每個平台附圖上限：AI 模式 9 張、ChatGPT 6 張、Flow 不限（書籤 10 張）。超過上限時輪流從各書挑，不集中在同一本。
- ChatGPT 免費版只送 yaml、第二節，學習圖卡另加指定那一則知識，避免太長。
- Flow 書籤是 1:4（沒有 1:3），任務句自動改寫成 1:4。

### 各平台注意事項

| 平台 | CDP | 說明 |
|---|---|---|
| AI 模式 | 9336（環境變數 `AM_CDP` 可改，9334 是另一個帳號） | 每張開新對話，抓完圖即刪對話（使用者規則）。 |
| Flow | 9337 | 海報、圖卡、橫幅用 Nano Banana 3（2026-12-12 Flow 已無 Pro），書籤用 Nano Banana 2.1（才有 1:4）。每本書第一張開新專案。可用環境變數 `MODEL` 改模型。 |
| ChatGPT | 9339 | 免費方案附件有額度，用完會顯示「上傳失敗」，要等數小時到一天才解除。 |

專用 Chrome（9336、9337、9339 等）不必先手動開：`gen.py` 呼叫的腳本需要時會在背景自己開，用完閒置約 45 秒後正常關閉，登入狀態保留（2026-12-14 起，共用模組 `~/.claude/skills/subagent-dispatch/scripts/lib/chrome-lease.js`）。`aimode.js --keep-tab` 留下的分頁保留 30 分鐘給 `aimode_grab.js`。想先開好：`node ~/.claude/skills/subagent-dispatch/scripts/lib/chrome-lease.js ensure 9339`。第一次登入仍由使用者在該視窗自己做。

## 步驟三：逐字核對

一張一張打開看（不要只看縮圖），對照單書 md：

1. 文字：書名、`en`、`author_en`、`question`、`NO.XX  STATUS`、學習圖卡每一行。錯字、缺字、多字、重複字、自己編的字都算錯。
2. 主角是不是 jobs.tsv 指定的素材；巨字是否取自 `theme` 或書名。
3. 風格漂移：學科色超過一小塊、出現灰階或立體陰影、版式不對（書籤版式 1/2/3）。

有錯的圖連同提示詞移到 `pic/<平台>/rejected/`，檔名後加錯處（例：`-缺author`）。不刪除。風格漂移另登記 `docs/issues.md`。

在 `pic/<平台>/README.md` 加一節「第 N 輪（日期）」核對表：檔名、主角、文字、問題。

## 步驟四：選圖與封面網頁（固定網址，2026-12-16 起一律用這個）

使用者在 https://claude.ai/artifact/TSWSbntvKu127KKKoMSgxD（slug `d61d57e2-b0fa-45a1-945e-81d7d38a6266`，「Unread Read 選圖與封面」）看展示網站上的每一張圖，依書、圖片類型、來源分類，自己決定否決哪些、每本書用哪張海報當封面。使用者要求之後都用這個網頁，不再另開新網頁。舊的「全平台選圖」網頁與 `build_picker.py` 不再使用。

- **資料庫**：`rejects/<圖片 id>` 存在表示否決；`covers/b<書號>` 的 `img` 是選定的封面（沒有就用網站預設）。只有擁有者能寫入。
- **更新網頁**（新圖上網站之後）：
  1. `uv run --quiet --with pillow python prompts/tools/build_site.py`
  2. `python3 .agents/skills/image-gen/scripts/build_review.py .review-build`：在主倉庫的 `.review-build/`（已 gitignore）寫出 `data.json`、每本書的縮圖包 `t-NN.json` 與大圖包 `l-NN.json`，最後列出 `CHANGED` 的檔案。
  3. 只用 `publish_files` 重新發布 `CHANGED` 的檔案到同一個 slug（每次最多 256 個檔、64 MiB）。
- **套用選擇**：用 `db_list` 讀 `rejects` 與 `covers`，存成 `{"rejects": [...], "covers": {"24": "..."}}`，再執行
  `python3 .agents/skills/image-gen/scripts/apply_review.py <檔案>`（先加 `--dry-run` 看一次）。否決的平台圖連同提示詞移到 `pic/<平台>/rejected/`（檔名加「-使用者否決」），參考圖庫的圖移到 `pic/archive/assets-rejected/`；封面寫進 `prompts/tools/cover_pick.json`，`build_site.py` 優先採用。之後重建網站與網頁、兩個倉庫都提交推送，已套用的 `rejects` 文件可以留著（圖已不在清單裡，網頁不會顯示）。

## 步驟五：提交

- 圖在私有倉庫：`safe_commit_push.py "<訊息>" --pic --agent "Claude Code" -- <逐一列出的路徑>`；路徑多時寫進檔案再用 `xargs`。
- 主倉庫寫 `docs/log.md`（先跑 `log_time.py`）、更新 `docs/todo.md`，再用 `safe_commit_push.py` 提交。
- 使用者選完圖後的匯出流程見 book-analysis Skill 步驟六。
