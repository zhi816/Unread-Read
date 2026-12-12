---
name: image-gen
description: >-
  Unread-Read 的生圖流程：從單書 md 排出生圖任務，組合通用提示詞與同學科參考圖（不附本書自己的圖），送 Google AI 模式、Google Flow、ChatGPT 批次生圖，存進 pic/<平台>/，再逐字核對、寫核對表、上選片網頁、提交。使用者說「跑圖」「補圖」「大量生圖」，或 book-analysis 走到生圖步驟時使用。
---

# image-gen（轉介檔）

本檔僅供 Claude Code 自動載入，不含任何獨立規則。正本為 [`.agents/skills/image-gen/SKILL.md`](../../../.agents/skills/image-gen/SKILL.md)。

1. 先讀取正本再依正本執行；若有出入一律以正本為準。
2. 正本提到的腳本皆位於 `.agents/skills/image-gen/scripts/`。
