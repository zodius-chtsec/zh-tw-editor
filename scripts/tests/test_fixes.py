#!/usr/bin/env python3
"""改編時補上的回歸測試：效能與 --fix-spacing 的檔案保護。

用法：python3 scripts/tests/test_fixes.py
"""
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "check_zh.py")


def run(path, *args, timeout=30):
    return subprocess.run([sys.executable, "-B", SCRIPT, path, *args], capture_output=True,
                          timeout=timeout, check=True)


def read(path):
    with open(path, "rb") as f:
        return f.read()


class RepoTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = os.path.join(tmp.name, "a.md")

    def write(self, text):
        with open(self.path, "wb") as f:
            f.write(text.encode("utf-8"))

    def test_long_quote_does_not_backtrack(self):
        self.write("這不是「" + "長" * 80 + "」的問題。\n")
        run(self.path, timeout=20)

    def test_fix_spacing_keeps_link_targets(self):
        targets = ["](./設定v2.md#步驟1說明)", "](#3版本說明)", "](img/架構v2圖.png)",
                   "[r]: ./文件v1.md", '<a href="x/中文abc.md">']
        self.write(f"見[設定{targets[0]}與[節{targets[1]}。\n\n![圖{targets[2]}\n\n"
                   f"{targets[3]}\n\n{targets[4]}連結</a>\n\n使用Python撰寫。\n")
        run(self.path, "--fix-spacing")
        out = read(self.path).decode("utf-8")
        for target in targets:
            self.assertIn(target, out)
        self.assertIn("使用 Python 撰寫", out)

    def test_fix_spacing_still_fixes_footnotes_and_bracket_labels(self):
        self.write("[^1]: 本系統使用Python撰寫。\n\n[注意]: 請使用Python版本\n")
        run(self.path, "--fix-spacing")
        self.assertEqual(read(self.path).decode("utf-8"),
                         "[^1]: 本系統使用 Python 撰寫。\n\n[注意]: 請使用 Python 版本\n")

    def test_fix_spacing_keeps_crlf_and_frontmatter(self):
        self.write("---\r\ntitle: 報告v1\r\n---\r\n\r\n中文abc\r\n第二行\r\n")
        run(self.path, "--fix-spacing")
        self.assertEqual(read(self.path),
                         "---\r\ntitle: 報告v1\r\n---\r\n\r\n中文 abc\r\n第二行\r\n".encode("utf-8"))

    def test_fix_spacing_never_overwrites_a_backup(self):
        self.write("中文abc\n")
        with open(self.path + ".bak", "wb") as f:
            f.write(b"keep")
        run(self.path, "--fix-spacing")
        self.assertEqual(read(self.path + ".bak"), b"keep")
        self.assertEqual(read(self.path + ".1.bak"), "中文abc\n".encode("utf-8"))


if __name__ == "__main__":
    unittest.main()
