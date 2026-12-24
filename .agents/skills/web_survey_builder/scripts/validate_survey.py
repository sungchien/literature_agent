#!/usr/bin/env python3
"""
web-survey-builder Skill 自動化合規與多媒體驗證腳本 (validate_survey.py)

驗證項目：
1. 檔案完整性檢查（index.html、Code.gs、SETUP_GUIDE.md）
2. Code.gs 安全性與結構檢查（COLUMNS 唯一性、LockService、doPost/doGet、防公式注入、NA 保留）
3. 前後端欄位對齊檢查（驗證 Code.gs 每個欄位是否均於 index.html 中有對應收集邏輯）
4. CORS 安全檢查（確認使用 text/plain 避開 Google Apps Script OPTIONS preflight）
5. 多媒體（圖片／圖表／影片）稽核：
   - 禁止 GitHub Pages 會破圖的根路徑 (/media/...)
   - 檢查本機檔案是否存在，且檔名大小寫完全一致（因應 GitHub Pages Linux 區分大小寫）
   - 檢查圖片 (> 2 MB 警告) 與影片 (> 15 MB 建議改用 YouTube、> 50 MB 阻斷) 大小
   - 偵測常見錯誤：將 YouTube watch?v= 誤貼入 iframe src（應改用 /embed/）
6. JavaScript 語法檢查（若系統已安裝 Node.js）
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import List, Set, Tuple

# Ensure UTF-8 stdout on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".avif"}
VIDEO_EXTS = {".mp4", ".webm", ".mov", ".m4v", ".ogg"}
SERVER_ONLY_KEYS = {"server_received_at"}


class AuditResult:
    def __init__(self) -> None:
        self.passes: List[str] = []
        self.warnings: List[str] = []
        self.failures: List[str] = []

    def ok(self, msg: str) -> None:
        self.passes.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def fail(self, msg: str) -> None:
        self.failures.append(msg)

    @property
    def passed(self) -> bool:
        return len(self.failures) == 0


def exact_case_exists(path: Path) -> bool:
    """Verify file exists with exact case match (critical for Windows -> GitHub Pages Linux)."""
    if not path.exists():
        return False
    try:
        current = path.resolve()
        # Walk relative parts from parent directory
        parts = path.parts
        cur_dir = Path(parts[0])
        for part in parts[1:]:
            if part in (".", ".."):
                cur_dir = cur_dir / part
                continue
            entries = {p.name for p in cur_dir.iterdir()}
            if part not in entries:
                return False
            cur_dir = cur_dir / part
        return current.exists()
    except OSError:
        return path.exists()


def extract_gas_columns(gs_text: str) -> List[str]:
    return re.findall(r'\{\s*key:\s*["\']([^"\']+)["\']', gs_text)


def key_accounted_in_html(key: str, html_text: str) -> bool:
    """
    Check whether a Code.gs column key is produced in index.html,
    either literally (name="key", "key":, key:) or via common dynamic JS template patterns.
    """
    if key in SERVER_ONLY_KEYS:
        return True
    # 1. Literal identifier occurrence in HTML/JS
    if re.search(rf'(?<![A-Za-z0-9_]){re.escape(key)}(?![A-Za-z0-9_])', html_text):
        return True

    # 2. Common dynamic template patterns used by web-survey-builder
    # e.g. mod_s0_help -> `mod_${m.id}_help` + id: "s0"
    m_mod = re.match(r'^([a-z]+)_([a-z0-9]+)_([a-z0-9_]+)$', key)
    if m_mod:
        prefix, mid, suffix = m_mod.groups()
        if f'_{suffix}' in html_text and (f'"{mid}"' in html_text or f"'{mid}'" in html_text):
            return True

    # e.g. eff_topic_pre -> `${item.key}_pre` + key: "eff_topic"
    m_suf = re.match(r'^(.+)_(pre|post|item|reason|help|diff)$', key)
    if m_suf:
        stem, suffix = m_suf.groups()
        if f'_{suffix}' in html_text and (f'"{stem}"' in html_text or f"'{stem}'" in html_text):
            return True

    # e.g. top_val_1_item -> `${prefix}_${rank}_item` + "top_val"
    m_rank = re.match(r'^([a-z0-9_]+)_(\d+)_(item|reason)$', key)
    if m_rank:
        grp, _rank, suffix = m_rank.groups()
        if f'_{suffix}' in html_text and (f'"{grp}"' in html_text or f"'{grp}'" in html_text):
            return True

    return False


def audit_media_references(html_path: Path, html_text: str, res: AuditResult) -> None:
    """Inspect all <img>, <video>, <source>, <iframe> media URLs & local files."""
    # Remove HTML comments and <script> blocks to avoid false positives on template literals
    clean_html = re.sub(r'<!--[\s\S]*?-->', '', html_text)
    clean_html = re.sub(r'<script[\s\S]*?</script>', '', clean_html, flags=re.IGNORECASE)

    # Also inspect JS strings that look like ./media/... or media/...
    script_media = re.findall(r'["\'](\.?/?media/[^"\'${}]+)["\']', html_text)

    tag_srcs: List[Tuple[str, str]] = []
    for tag in ("img", "video", "source", "iframe"):
        for match in re.finditer(rf'<{tag}\b[^>]*>', clean_html, flags=re.IGNORECASE):
            tag_str = match.group(0)
            for attr in ("src", "poster"):
                m_attr = re.search(rf'\b{attr}\s*=\s*["\']([^"\']+)["\']', tag_str, flags=re.IGNORECASE)
                if m_attr:
                    tag_srcs.append((tag.lower(), m_attr.group(1).strip()))

    for m_path in script_media:
        tag_srcs.append(("script", m_path.strip()))

    if not tag_srcs:
        res.ok("多媒體檢核：本問卷未引用本機圖片或嵌入影片（純文字／量表型問卷）。")
        return

    seen: Set[str] = set()
    html_dir = html_path.parent
    local_count = 0
    external_count = 0

    for tag, url in tag_srcs:
        if url in seen or "${" in url:
            continue
        seen.add(url)

        if re.match(r'^(https?://|//|data:|blob:)', url, flags=re.IGNORECASE):
            external_count += 1
            if tag == "iframe" and re.search(r'youtube\.com/watch\?v=', url, flags=re.IGNORECASE):
                res.fail(
                    f"YouTube 嵌入錯誤：<iframe> 使用了 '{url}'，請改為 "
                    f"'https://www.youtube-nocookie.com/embed/<VIDEO_ID>' 否則瀏覽器會拒絕顯示。"
                )
            continue

        # Local path check
        local_count += 1
        if url.startswith("/"):
            res.fail(
                f"GitHub Pages 路徑地雷：'{url}' 以 '/' 開頭，部署至專案子路徑會 404 破圖，請改為相對路徑 '.{url}'。"
            )
            continue

        # Strip query/hash if any
        clean_rel = url.split("?")[0].split("#")[0]
        target = html_dir / clean_rel

        if not target.exists():
            res.fail(f"找不到本機多媒體檔案：'{url}'（預期路徑：{target}）。")
            continue

        if not exact_case_exists(target):
            res.fail(
                f"檔名大小寫不一致：HTML 寫 '{url}'，但磁碟檔案大小寫不同，push 至 GitHub Pages (Linux) 將會破圖！"
            )

        # Filename safety
        fname = target.name
        if " " in fname or not fname.isascii():
            res.warn(f"多媒體檔名建議改為純英文數字與底線（避免跨平台編碼問題）：'{url}'。")

        # Size limits
        size_mb = target.stat().st_size / (1024 * 1024)
        ext = target.suffix.lower()
        if size_mb > 50:
            res.fail(f"多媒體檔案過大（{size_mb:.1f} MB > 50 MB）：'{url}'，不適合放進 GitHub，請改傳 YouTube 或外部空間。")
        elif ext in VIDEO_EXTS and size_mb > 15:
            res.warn(f"影片檔案偏大（{size_mb:.1f} MB > 15 MB）：'{url}'，建議改上傳 YouTube（設為不公開 Unlisted）再以 iframe 嵌入。")
        elif ext in IMAGE_EXTS and size_mb > 2:
            res.warn(f"圖片檔案偏大（{size_mb:.1f} MB > 2 MB）：'{url}'，建議壓縮為 < 1 MB 的 WebP/JPG/PNG 以加快手機載入。")

    res.ok(f"多媒體掃描完成：檢查 {local_count} 個本機素材與 {external_count} 個外部嵌入資源。")


def check_js_syntax(html_path: Path, gas_path: Path, res: AuditResult) -> None:
    node_bin = shutil.which("node")
    if not node_bin:
        res.warn("本機未偵測到 Node.js，略過 JavaScript 語法編譯檢查（建議於瀏覽器開啟 console 確認）。")
        return

    checker = r"""
const fs = require('fs');
const html = fs.readFileSync(process.argv[1], 'utf8');
const gas = fs.readFileSync(process.argv[2], 'utf8');

const scripts = [...html.matchAll(/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/gi)];
if (scripts.length === 0) {
  console.error('No inline <script> found in HTML');
  process.exit(2);
}
scripts.forEach((m, idx) => {
  try {
    new Function(m[1]);
  } catch (e) {
    console.error(`HTML <script> #${idx + 1} syntax error: ${e.message}`);
    process.exit(3);
  }
});

try {
  new Function(gas);
} catch (e) {
  console.error(`Code.gs syntax error: ${e.message}`);
  process.exit(4);
}
console.log('OK');
"""
    proc = subprocess.run(
        [node_bin, "-e", checker, str(html_path), str(gas_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode == 0:
        res.ok("JavaScript 語法檢查（index.html 內嵌腳本 ＋ Code.gs）：通過。")
    else:
        detail = (proc.stderr or proc.stdout).strip()
        res.fail(f"JavaScript 語法錯誤：{detail}")


def validate(html_path: Path, gas_path: Path, guide_path: Path | None) -> AuditResult:
    res = AuditResult()

    # 1. File existence
    if not html_path.exists():
        res.fail(f"找不到網頁檔案：{html_path}")
        return res
    if not gas_path.exists():
        res.fail(f"找不到 Apps Script 檔案：{gas_path}")
        return res
    if guide_path is not None:
        if guide_path.exists():
            res.ok(f"部署手冊檔案存在：{guide_path.name}")
        else:
            res.fail(f"找不到指定的部署手冊：{guide_path}")

    html_text = html_path.read_text(encoding="utf-8")
    gs_text = gas_path.read_text(encoding="utf-8")

    # 2. Code.gs structural & security checks
    gs_keys = extract_gas_columns(gs_text)
    if not gs_keys:
        res.fail("Code.gs 中未偵測到 COLUMNS 欄位陣列定義。")
    else:
        seen_k: Set[str] = set()
        dups = [k for k in gs_keys if k in seen_k or seen_k.add(k)]
        if dups:
            res.fail(f"Code.gs 的 COLUMNS 含有重複欄位代碼：{dups}")
        else:
            res.ok(f"Code.gs 欄位定義完整且無重複（共 {len(gs_keys)} 欄）。")

    for required_symbol, desc in [
        ("function doPost", "POST 接收函式 doPost"),
        ("function doGet", "GET 健康檢查函式 doGet"),
        ("LockService", "併發寫入鎖定 LockService"),
        ("setupSheets", "表頭初始化函式 setupSheets"),
    ]:
        if required_symbol in gs_text:
            res.ok(f"Code.gs 包含 {desc}。")
        else:
            res.fail(f"Code.gs 缺少必要機制：{desc}（{required_symbol}）。")

    if re.search(r'\^\[=\+\\-@', gs_text):
        res.ok("Code.gs 包含試算表公式注入防護（Formula Injection Guard）。")
    else:
        res.warn("Code.gs 未偵測到標準公式注入防護正則，請確認文字欄位有過濾開頭之 = + - @。")

    # NA check
    html_has_na = bool(re.search(r'value=["\']NA["\']', html_text))
    if html_has_na:
        if "allowNa" in gs_text and '"NA"' in gs_text:
            res.ok("前後端皆已正確實作 NA 選項與純文字 'NA' 保留邏輯。")
        else:
            res.fail("前端網頁包含 value=\"NA\" 選項，但 Code.gs 未偵測到 allowNa 保留邏輯（可能誤存為空值）。")

    # 3. CORS-safe fetch check
    if "text/plain" in html_text:
        res.ok("index.html 採用 CORS-Safe 'text/plain' 送出至 Google Apps Script。")
    else:
        res.fail("index.html 未偵測到 'text/plain' Content-Type，送往 Google Apps Script 可能觸發 CORS preflight 失敗。")

    if re.search(r'Content-Type["\']?\s*:\s*["\']application/json', html_text, flags=re.IGNORECASE):
        res.fail("index.html 的 fetch header 使用了 'application/json'，這會導致 Google Apps Script CORS 失敗，請改為 'text/plain;charset=utf-8'。")

    if "PASTE_YOUR_" in html_text:
        res.warn("index.html 目前仍為佔位網址（預覽測試模式）；正式發放前請填入 Google Apps Script Web App URL。")

    # 4. Schema alignment (Code.gs -> index.html)
    unaccounted = [k for k in gs_keys if not key_accounted_in_html(k, html_text)]
    if unaccounted:
        res.fail(f"欄位對齊失敗！以下 Code.gs 欄位在 index.html 中找不到對應定義：{unaccounted}")
    else:
        res.ok(f"前後端欄位對齊檢查：Code.gs 全部 {len(gs_keys)} 個欄位皆有對應來源。")

    # 5. Media check
    audit_media_references(html_path, html_text, res)

    # 6. JS syntax check
    check_js_syntax(html_path, gas_path, res)

    return res


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate generated web survey (index.html + Code.gs + SETUP_GUIDE.md)")
    parser.add_argument("--html", required=True, type=Path, help="Path to index.html")
    parser.add_argument("--gas", required=True, type=Path, help="Path to Code.gs")
    parser.add_argument("--guide", required=False, type=Path, default=None, help="Path to SETUP_GUIDE.md")
    args = parser.parse_args()

    res = validate(args.html, args.gas, args.guide)

    print("=" * 68)
    print(" web-survey-builder 自動化合規與多媒體驗證報告")
    print("=" * 68)
    for msg in res.passes:
        print(f"[PASS] {msg}")
    for msg in res.warnings:
        print(f"[WARN] {msg}")
    for msg in res.failures:
        print(f"[FAIL] {msg}")
    print("-" * 68)

    if res.passed:
        print(f"最終判定：[PASS]（通過 {len(res.passes)} 項，提醒 {len(res.warnings)} 項，失敗 0 項）")
        return 0
    else:
        print(f"最終判定：[FAIL]（通過 {len(res.passes)} 項，提醒 {len(res.warnings)} 項，失敗 {len(res.failures)} 項）")
        return 1


if __name__ == "__main__":
    sys.exit(main())
