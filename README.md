# Unread / Read

> **「書架上的每一本，讀過，與還沒。」**
>
> 線上展示：<https://zhi816.github.io/Unread-Read/>

`Unread / Read` 是一個結合 **統一風格 AI 圖像生成 Agent** 與 **個人四學科藏書紀錄（物理、數學、心理學、哲學）** 的專案，同時作為「第十二週作業：統一風格圖像產生的 Agent（11/24）」的企劃與提示詞資產庫。

---

## 專案定位

1. **作業**：一個統一風格的 AI 圖像 Agent。一份通用提示詞，加上單書內容 md 與同學科、同類型的參考圖，穩定產出海報（2:3）、學習圖卡（3:4）、橫幅（16:9）與書籤（1:3）。
2. **日常**：記錄購入的物理、數學、心理學與哲學書籍，每張圖印上 `NO.XX  STATUS: READ／UNREAD` 追蹤閱讀狀態。

## 視覺規範速覽

- **美學語言**：平滑黑色細線構成的線場、與線場咬合的巨字、瑞士網格排版。
- **色彩預算 65 / 25 / 10**：純白 `#FFFFFF`、純黑 `#0A0A0A`、單一學科色（物理 `#FF4F00`、數學 `#2662FE`、心理學 `#0FA05C`、哲學 `#D80C65`）。

## 從哪裡看起

- 展示網站原始檔：[`site/`](site/index.html)（書目、圖庫、方法與單書頁；資料與縮圖由 `prompts/tools/build_site.py` 產生）
- 通用提示詞：[`prompts/system-instructions.md`](prompts/system-instructions.md)
- 製作流程說明：[`docs/process.md`](docs/process.md)
- 書單：[`books/all-books.md`](books/all-books.md)
- 成品與參考圖庫：[`assets/`](assets/)
- 目錄架構與維護規範：[`AGENTS.md`](AGENTS.md)
