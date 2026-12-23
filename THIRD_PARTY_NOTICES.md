# zh-tw-editor — 第三方內容清冊

本 repo 的 `SKILL.md`、`references/`、`scripts/` 改編自下列 MIT 授權專案。

## 清冊

| # | 上游 | 版本 | 關係 | 授權 | 授權全文 |
|---|---|---|---|---|---|
| 1 | [LCY000/zh-tw-writing](https://github.com/LCY000/zh-tw-writing) | 1.2.0（tag `v1.2.0`，`3f1386852688b59ea16b619a89b50b417586e8e4`） | 直接改編：寫作規範、詞表、字型、檢查腳本與測試 | MIT，© 2026 LCY000 | `LICENSE-zh-tw-writing` |
| 2 | [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh) | 2026-09-23 修訂（`f4518a8eab97b8bfebc66a89d34320a89bef6930`） | 直接改編：編輯原則、工作流程、`references/ai-patterns.md` 部分模式 | MIT，© 2026 歸藏 | `LICENSE-humanizer-zh` |
| 3 | [blader/humanizer](https://github.com/blader/humanizer) | v3.0.0（依 #2 自述） | #2 的原始專案 | MIT，© 2025 Siqi Chen | `LICENSE-humanizer` |
| 4 | [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) | 未指明版本 | #2 自述參考 | MIT，© 2025 Hardik Pandya | `LICENSE-stop-slop` |

授權於 2026-12-23 逐一查閱上游 `LICENSE`。#1 的 `v1.2.0` 為 MIT、無 `NOTICE`。

⚠️ #1 自 `v1.3.0` 起改用 **Apache-2.0** 並附 `NOTICE`。日後若帶入 1.3.0 以後的內容，需一併帶入授權全文與 `NOTICE`，並更新本清冊。

## 本 repo 的改動

- `SKILL.md`：併入 #2 的編輯原則與流程，改名為 zh-tw-editor。
- `references/ai-patterns.md`：併入 #2 的模式。
- `references/terms.md`：例外清單加技術文件常用詞；「回滾」「狀態欄」由「直接改用」移到「看語意判斷」。
- `scripts/check_zh.py`：修長引文造成的指數回溯；`--fix-spacing` 保留連結目標、HTML 標籤與 CRLF，不覆蓋既有備份。
- `scripts/tests/cases_fixes.py`、`scripts/tests/test_fixes.py`：新增上述改動的回歸案例。
