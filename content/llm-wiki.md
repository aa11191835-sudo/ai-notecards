---
title: Karpathy 的 LLM Wiki 模式
summary: 讓 AI 持續整理知識，而不是每次從頭查
tag: 方法
date: 2026-12-29
source: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
---
## 這是什麼
分三層：原始資料（只讀）、由 AI 維護的 wiki、規定做法的 schema 檔（如 [[agents-md]]）。

## 怎麼做
1. **Ingest**：丟入新資料，AI 摘要並更新相關頁面
2. **Query**：向 wiki 提問，好答案可以存回成新頁
3. **Lint**：定期檢查矛盾、過時與孤立頁面

## 注意事項
- AI 摘要可能出錯，重要內容要回原始來源核對
- 本站是簡化版：保留 raw、content、schema 三層
