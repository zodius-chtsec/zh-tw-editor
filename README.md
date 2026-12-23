# zh-tw-editor

給 Claude Code 用的繁體中文（台灣）寫作與潤稿 skill，附一支檢查腳本。適合撰寫或潤飾要交給別人看的中文文件，例如報告、企劃書、正式信件、說明文件與簡報講稿，也可以用來把英文翻成繁體中文。

規範涵蓋編輯優先順序、去除 AI 腔與模板化表達、忠實原文、句子節奏與標點、台灣用語與翻譯腔、中英文混排，以及產出 HTML、PDF、Word 時的字型設定，完整內容見 `SKILL.md`。

## 適用範圍

除了撰寫新文件，潤稿、校對、去 AI 腔、統一 HTML、PDF 或 Word 的排版，以及英翻中也會用到這個 skill。只要產出物是正式或要發表的中文文字，即使沒有特別提到風格，Claude 也會套用。

平常用中文回覆對話、程式碼與程式註解、commit 訊息、中翻英，以及要保留簡體的內容，都不會套用。這個 skill 也不用來判斷文字是不是 AI 寫的，不保證能通過 AI 偵測。

## 安裝

把整個資料夾放進 Claude Code 的 skills 目錄即可，個人使用放 `~/.claude/skills/`，只給單一專案用就放該專案的 `.claude/skills/`：

```bash
git clone https://github.com/zodius-chtsec/zh-tw-editor.git ~/.claude/skills/zh-tw-editor
```

裝好後，在 Claude Code 裡輸入 `/zh-tw-editor` 可以直接呼叫，撰寫或潤稿正式中文文件時也會自動套用。之後要更新，到安裝目錄執行 `git pull`。

## 目錄結構

| 路徑 | 內容 |
|---|---|
| `SKILL.md` | 主規範，Claude 每次套用都會讀 |
| `references/ai-phrases.md` | AI 腔用語清單，分強提示、弱提示與需要來源三級 |
| `references/ai-patterns.md` | 查詞抓不到的結構型 AI 腔，附改寫前後與該保留的例子 |
| `references/terms.md` | 台灣與中國用語對照、看語意才能判斷的詞、翻譯腔 |
| `references/fonts.md` | 產出 HTML、PDF、Word 時的字型設定 |
| `scripts/check_zh.py` | 檢查腳本 |
| `scripts/tests/` | 檢查腳本的回歸測試 |

Claude 只在需要時才讀 `references/` 裡的檔案，其中 `ai-phrases.md` 與 `terms.md` 也是檢查腳本的詞庫。

## 檢查腳本

`scripts/check_zh.py` 需要 Python 3.8 以上，只用到標準函式庫，支援 `.md`、`.html`、`.txt`：

```bash
python3 scripts/check_zh.py 文件.md                     # 只檢查，不改檔
python3 scripts/check_zh.py 文件.md --fix-spacing       # 自動補中英空格，原檔另存 .bak
python3 scripts/check_zh.py 文件.md --min 2.5 --max 4.5 # 調整每句逗號數的建議範圍
```

每句逗號數的建議範圍預設是 2.8 到 4，說明文件或條列較多的文件句號本來就多，可以放寬。`--fix-spacing` 會先把原檔備份成 `文件.md.bak`，這個檔名已經存在時依序改用 `文件.md.1.bak`、`文件.md.2.bak`，不會蓋掉舊的備份。

報告分成句子節奏、AI 腔、標點與台灣用語四類，每則提醒附行號與所屬章節。檢查結果是提醒，不是硬性規定，判斷方式見 `SKILL.md` 的「檢查方式」一節。

## 修改與測試

改了 `check_zh.py` 或 `references/` 裡的清單之後，跑一次測試，全部通過才算改好：

```bash
python3 scripts/tests/run_tests.py
python3 scripts/tests/test_fixes.py
```

`run_tests.py` 會一併執行同一個資料夾裡所有 `cases_*.py` 的案例，新增案例時照現有檔案的格式寫。檢查腳本靠固定格式解析 `references/ai-phrases.md` 與 `references/terms.md`，修改這兩份清單時，分類行與表格欄位的格式要保持一致，各檔開頭有說明。

## 授權與來源

本專案以 MIT 授權釋出，內容改編自 LCY000/zh-tw-writing 1.2.0 與 op7418/Humanizer-zh，後者又參考 blader/humanizer 與 hardikpandya/stop-slop，四個上游都是 MIT 授權。各上游的版本、改動範圍與授權全文見 `THIRD_PARTY_NOTICES.md` 與 `LICENSE-*` 檔案。

zh-tw-writing 從 1.3.0 起改用 Apache-2.0 授權並附 `NOTICE`，日後要帶入 1.3.0 以後的內容，需要一併帶入授權全文與 `NOTICE`，並更新 `THIRD_PARTY_NOTICES.md`。
