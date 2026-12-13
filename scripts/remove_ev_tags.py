#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scripts/remove_ev_tags.py

用途：
在論文初稿完成對抗式審查、事實稽核與人類總主持人（PI）終局裁決後，
批次移除正文中暫時性的證據溯源錨點標籤（如 [EV-01]、[EV-02]、[EV1]），
並自動清理標籤移除後產生的多餘空白，輸出潔淨的 APA 第七版定稿文本。

用法：
  # 1. 預覽將被移除的 [EV-XX] 標籤（不修改檔案）
  python scripts/remove_ev_tags.py 03_drafts/02_literature_review_draft.md --dry-run

  # 2. 輸出潔淨定稿至新檔案（預設自動命名為 *_final.md，保留含錨點之初稿）
  python scripts/remove_ev_tags.py 03_drafts/02_literature_review_draft.md

  # 3. 指定輸出檔案路徑
  python scripts/remove_ev_tags.py 03_drafts/02_literature_review_draft.md -o 03_drafts/02_literature_review_final.md

  # 4. 原地覆寫原檔（建議搭配 --backup 保留 .bak 備份）
  python scripts/remove_ev_tags.py 03_drafts/02_literature_review_draft.md --in-place --backup
"""

import argparse
import re
import shutil
import sys
from pathlib import Path
from typing import List, Tuple

# 確保 Windows 終端機 UTF-8 編碼輸出正常
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

# 支援單一或連續/群組式標籤：[EV-01]、[EV1]、[EV-01][EV-02]、[EV-01, EV-02]、[EV-01；EV-02]
SINGLE_EV_PATTERN = re.compile(r"\[(EV-?\d+(?:\s*[,;、；]\s*(?:EV-?)?\d+)*)\]")
EV_BLOCK_PATTERN = re.compile(
    r"(?P<pre>[ \t]*)"
    r"\[EV-?\d+(?:\s*[,;、；]\s*(?:EV-?)?\d+)*\]"
    r"(?:[ \t]*[,;、；]?[ \t]*\[EV-?\d+(?:\s*[,;、；]\s*(?:EV-?)?\d+)*\])*"
    r"(?P<post>[ \t]*)"
)
APA_CITE_PATTERN = re.compile(
    r"[\(（][A-Z][A-Za-zÀ-ÖØ-öø-ÿ\-&\s\.]+,\s*\d{4}[a-z]?[^\)\）]*[\)）]"
    r"|[A-Z][A-Za-zÀ-ÖØ-öø-ÿ\-]+\s*(?:等人|et al\.)?\s*[\(（]\d{4}[a-z]?[\)）]"
)
PUNCT_AFTER_TAG = set(".,;:!?。，、；：！？)）")


def clean_line_ev_tags(line: str) -> Tuple[str, List[str]]:
    """移除單行文字中的 [EV-XX] 標籤並僅清理標籤鄰接空白，回傳 (清理後文字, 移除標籤清單)。"""
    removed = SINGLE_EV_PATTERN.findall(line)
    if not removed:
        return line, []

    def _replace_match(m: re.Match) -> str:
        pre = m.group("pre")
        post = m.group("post")
        start = m.start()
        end = m.end()
        next_char = line[end : end + 1]

        # 標籤位於行首：保留原本縮排（若 start == 0 則清空 post 空白）
        if start == 0:
            return pre if pre else ""
        # 標籤後方緊接標點（或右括號）：連同前後空白一併移除
        if next_char and next_char in PUNCT_AFTER_TAG:
            return ""
        # 標籤位於行尾（只剩換行符或字串結尾）：移除前後多餘空白
        if not next_char or next_char in ("\r", "\n"):
            return ""
        # 標籤夾在兩個詞之間且兩側都有空白：保留一個半形空白
        if pre and post:
            return " "
        return pre or post

    cleaned = EV_BLOCK_PATTERN.sub(_replace_match, line)
    return cleaned, removed


def remove_ev_tags_from_text(text: str) -> Tuple[str, List[str]]:
    """逐行移除 Markdown 文本中的 [EV-XX] 標籤（跳過程式碼區塊），回傳 (清理後全文, 移除標籤清單)。"""
    all_removed: List[str] = []
    out_lines: List[str] = []
    in_fenced_code = False

    for line in text.splitlines(keepends=True):
        stripped = line.lstrip()
        if stripped.startswith("```"):
            in_fenced_code = not in_fenced_code
            out_lines.append(line)
            continue

        if in_fenced_code:
            out_lines.append(line)
            continue

        cleaned_line, removed = clean_line_ev_tags(line)
        all_removed.extend(removed)
        out_lines.append(cleaned_line)

    return "".join(out_lines), all_removed


def default_output_path(input_path: Path) -> Path:
    """依輸入檔名推導預設潔淨輸出檔路徑（保留原草稿）。"""
    stem = input_path.stem
    if stem.endswith("_draft"):
        new_stem = stem[: -len("_draft")] + "_final"
    else:
        new_stem = stem + "_final"
    return input_path.with_name(f"{new_stem}{input_path.suffix}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="批次移除論文草稿中之 [EV-XX] 暫時性證據錨點，輸出潔淨 APA 定稿版"
    )
    parser.add_argument(
        "input_path",
        nargs="?",
        default="03_drafts/02_literature_review_draft.md",
        help="待清理之草稿 Markdown 檔案路徑（預設：03_drafts/02_literature_review_draft.md）",
    )
    parser.add_argument(
        "-o",
        "--output",
        dest="output_path",
        default=None,
        help="指定輸出潔淨檔案路徑（預設自動命名為 *_final.md）",
    )
    parser.add_argument(
        "-i",
        "--in-place",
        action="store_true",
        help="直接覆寫原檔案（未指定時預設另存新檔以保留原草稿）",
    )
    parser.add_argument(
        "--backup",
        action="store_true",
        help="搭配 --in-place 使用時，先行備份原檔為 *.bak",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="僅檢查並預覽將移除之 [EV-XX] 標籤數量，不寫入任何檔案",
    )

    args = parser.parse_args()
    in_path = Path(args.input_path)
    if not in_path.exists():
        print(f"[錯誤] 找不到目標檔案：{in_path}")
        return 1

    original_text = in_path.read_text(encoding="utf-8")
    cleaned_text, removed_tags = remove_ev_tags_from_text(original_text)
    apa_cites = APA_CITE_PATTERN.findall(cleaned_text)

    print("==================================================================")
    print(f"[資訊] [EV-XX] 證據錨點批次清理檢查：{in_path}")
    print("==================================================================")
    print(f"   * 偵測並可移除之標籤總數 : {len(removed_tags)} 處")
    if removed_tags:
        unique_tags = list(dict.fromkeys(removed_tags))
        print(f"   * 涵蓋獨立標籤清單       : {', '.join(unique_tags)}")
    print(f"   * 清理後保留之 APA 引註  : {len(apa_cites)} 處")

    if removed_tags and len(apa_cites) == 0:
        print("[警告] 偵測到正文含有 [EV-XX] 標籤，但清理後未偵測到任何 APA 文內引註！")
        print("       請先確認初稿是否已落實『APA ＋ [EV-XX] 雙重標註』，避免移除標籤後失去引註出處。")

    residual = SINGLE_EV_PATTERN.findall(cleaned_text)
    if residual:
        print(f"[警告] 仍有 {len(residual)} 處殘留標籤（可能位於程式碼區塊內）：{', '.join(residual)}")

    if args.dry_run:
        print("------------------------------------------------------------------")
        print("[預覽模式] 未寫入任何檔案。")
        print("==================================================================")
        return 0

    if args.in_place:
        out_path = in_path
        if args.backup:
            bak_path = in_path.with_suffix(in_path.suffix + ".bak")
            shutil.copy2(in_path, bak_path)
            print(f"   * 已建立原檔備份         : {bak_path}")
    elif args.output_path:
        out_path = Path(args.output_path)
    else:
        out_path = default_output_path(in_path)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(cleaned_text, encoding="utf-8")

    print("------------------------------------------------------------------")
    print(f"[成功] 已輸出潔淨 APA 定稿檔案：{out_path}")
    print("==================================================================")
    return 0


if __name__ == "__main__":
    sys.exit(main())
