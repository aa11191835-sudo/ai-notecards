---
title: 用 AGENTS.md 幫 AI 寫工作守則
summary: 規則寫一次，AI 每次開工都照做
tag: 工具
date: 2026-12-29
source: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
---
## 這是什麼
放在專案根目錄的說明檔，告訴 AI 專案結構、規則與流程。Codex 常用 `AGENTS.md`，Claude Code 用 `CLAUDE.md`。

## 怎麼做
1. 寫下專案目標與資料夾用途
2. 寫下固定流程，例如「新增頁面」有哪幾步
3. 寫下禁止事項
4. 在 `CLAUDE.md` 寫一行 `@AGENTS.md`，兩邊共用同一份規則

## 注意事項
- 規則要具體、可檢查，「寫好一點」沒有用
- AI 做錯一次，就把那條規則補進去
- 相關：[[llm-wiki]]
