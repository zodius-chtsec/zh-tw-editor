# zh-tw-editor

給 Claude Code 用的繁體中文（台灣）寫作與潤稿 skill，附一支檢查腳本。適合撰寫或潤飾要交給別人看的中文文件，例如報告、企劃書、正式信件、說明文件與簡報講稿，也可以用來把英文翻成繁體中文。

規範涵蓋編輯優先順序、去除 AI 腔與模板化表達、忠實原文、句子節奏與標點、台灣用語與翻譯腔、中英文混排，以及產出 HTML、PDF、Word 時的字型設定，完整內容見 `SKILL.md`。

## 安裝

把整個資料夾放進 Claude Code 的 skills 目錄即可，個人使用放 `~/.claude/skills/`，只給單一專案用就放該專案的 `.claude/skills/`：

```bash
git clone https://github.com/zodius-chtsec/zh-tw-editor.git ~/.claude/skills/zh-tw-editor
```

裝好後，在 Claude Code 裡輸入 `/zh-tw-editor` 可以直接呼叫，撰寫或潤稿正式中文文件時也會自動套用。

## 檢查腳本

`scripts/check_zh.py` 只需要 Python 3 標準函式庫，支援 `.md`、`.html`、`.txt`：

```bash
python3 scripts/check_zh.py 文件.md                 # 只檢查，不改檔
python3 scripts/check_zh.py 文件.md --fix-spacing   # 自動補中英空格，原檔另存 .bak
```

報告分成句子節奏、AI 腔、標點與台灣用語四類，每則提醒附行號與所屬章節。檢查結果是提醒，不是硬性規定，判斷方式見 `SKILL.md` 的「檢查方式」一節。

## 測試

```bash
python3 scripts/tests/run_tests.py
python3 scripts/tests/test_fixes.py
```

## 授權與來源

本專案以 MIT 授權釋出，內容改編自 LCY000/zh-tw-writing 1.2.0 與 op7418/Humanizer-zh，後者又參考 blader/humanizer 與 hardikpandya/stop-slop，四個上游都是 MIT 授權。各上游的版本、改動範圍與授權全文見 `THIRD_PARTY_NOTICES.md` 與 `LICENSE-*` 檔案。
