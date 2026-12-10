#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
多代理學術研究團隊前置資產盤點、藍圖初始化與合規驗證工具 (team_blueprint_tool.py)

用途：
1. check-inputs : 盤點根目錄 PROJECT.md、01_papers/、02_notes/ 與 03_drafts/ 前置研究資產。
2. init         : 從 resources/team_blueprint_template.md 初始化 02_notes/research_team_blueprint.md。
3. validate     : 驗證藍圖是否具備 7 項 Frontmatter、4 大標準章節、4 角色互斥寫入路徑及治理關鍵字。

用法：
  python skills/research_team_orchestrator/scripts/team_blueprint_tool.py check-inputs
  python skills/research_team_orchestrator/scripts/team_blueprint_tool.py init
  python skills/research_team_orchestrator/scripts/team_blueprint_tool.py validate 02_notes/research_team_blueprint.md
"""

import argparse
import re
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Tuple

# 解決 Windows 終端機 UTF-8 編碼輸出問題
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

BLUEPRINT_FRONTMATTER_FIELDS = [
    "type",
    "blueprint_version",
    "project_title",
    "topology_pattern",
    "agent_count",
    "hitl_gates",
    "created_date",
]

BLUEPRINT_SECTIONS: List[Tuple[int, str]] = [
    (1, "團隊總覽與協作拓撲選型"),
    (2, "角色名冊與最小權限邊界表"),
    (3, "結構化交接契約與人類審查閘門"),
    (4, "Antigravity 2.0 派工與隔離驗證試跑計畫"),
]

REQUIRED_GOVERNANCE_KEYWORDS = ["唯讀", "禁止", "HITL", "隔離"]
REQUIRED_ROLE_KEYWORDS = [
    ("角色 A（協調與大綱總監）", ["協調", "大綱"]),
    ("角色 B（實證檢索員）", ["實證檢索"]),
    ("角色 C（學術撰稿員）", ["學術撰稿"]),
    ("角色 D（事實稽核員）", ["事實稽核"]),
]


def find_workspace_root() -> Path:
    """向上搜尋包含 PROJECT.md 或 02_notes/ 的工作區根目錄。"""
    current = Path.cwd()
    for p in [current, current.parent, current.parent.parent, current.parent.parent.parent]:
        if (p / "PROJECT.md").exists() or (p / "02_notes").exists():
            return p
    return current


def parse_frontmatter(content: str) -> Tuple[Dict[str, str], List[str]]:
    """解析 YAML Frontmatter 並檢查必備欄位。"""
    errors: List[str] = []
    values: Dict[str, str] = {}
    if not content.startswith("---"):
        errors.append("缺少開頭 YAML Frontmatter 分隔線 (---)")
        return values, errors

    parts = content.split("---", 2)
    if len(parts) < 3:
        errors.append("YAML Frontmatter 未正確閉合 (需要第二個 ---)")
        return values, errors

    fm_text = parts[1]
    for field in BLUEPRINT_FRONTMATTER_FIELDS:
        match = re.search(rf"^{field}\s*:\s*(.+)$", fm_text, re.MULTILINE)
        if not match:
            errors.append(f"Frontmatter 缺少必備欄位：{field}")
        else:
            values[field] = match.group(1).strip().strip('"').strip("'")
    return values, errors


def check_write_path_exclusivity(content: str) -> List[str]:
    """檢查角色表第 4 欄（允許寫入路徑）是否與其他 AI 角色衝突或觸及 01_papers/。"""
    errors: List[str] = []
    ai_role_markers = ["角色 A", "角色 B", "角色 C", "角色 D"]
    write_paths_owner: Dict[str, str] = {}

    for line in content.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if len(cells) < 5:
            continue

        role_cell = cells[0]
        write_cell = cells[3]
        matched_role = next((m for m in ai_role_markers if m in role_cell), None)
        if not matched_role:
            continue

        paths = re.findall(r"`([^`]+)`", write_cell)
        if not paths:
            errors.append(f"{matched_role} 之「允許寫入路徑」欄位未以反引號標明具體產出檔路徑。")
            continue

        for p in paths:
            norm_path = p.strip().lstrip("./")
            if norm_path.startswith("01_papers"):
                errors.append(f"{matched_role} 違反原件保護規範，不可將「{norm_path}」列為允許寫入路徑。")
            if norm_path in write_paths_owner and write_paths_owner[norm_path] != matched_role:
                errors.append(
                    f"寫入路徑未嚴格互斥：「{norm_path}」同時授權給 {write_paths_owner[norm_path]} 與 {matched_role}。"
                )
            else:
                write_paths_owner[norm_path] = matched_role

    return errors


def cmd_check_inputs(args) -> int:
    """掃描並回報工作區前置研究資產就緒狀態。"""
    root = find_workspace_root()

    checks = [
        ("研究規格書 (PROJECT.md)", root / "PROJECT.md", "file", True),
        ("本機向量索引 (01_papers/vector_index.json)", root / "01_papers" / "vector_index.json", "file", True),
        ("原子閱讀卡片目錄 (02_notes/cards/)", root / "02_notes" / "cards", "dir_nonempty", False),
        ("跨篇主題探索報告 (02_notes/topic_landscape.md)", root / "02_notes" / "topic_landscape.md", "file", False),
        ("跨篇文獻比較矩陣 (02_notes/literature_matrix.md)", root / "02_notes" / "literature_matrix.md", "file", False),
        ("學術空白防禦報告 (02_notes/research_gap_statement.md)", root / "02_notes" / "research_gap_statement.md", "file", False),
        ("多代理團隊藍圖 (02_notes/research_team_blueprint.md)", root / "02_notes" / "research_team_blueprint.md", "file", False),
        ("章節草稿與交接目錄 (03_drafts/)", root / "03_drafts", "dir", False),
    ]

    print("==================================================================")
    print(f"[資訊] 第十章多代理團隊前置資產盤點（工作區：{root}）")
    print("==================================================================")

    missing_required = 0
    for label, path, kind, required in checks:
        if kind == "file":
            if path.is_file():
                status = "[就緒]"
            else:
                status = "[缺失]" if required else "[尚未建立]"
                if required:
                    missing_required += 1
        elif kind == "dir":
            status = "[就緒]" if path.is_dir() else "[尚未建立]"
        else:  # dir_nonempty
            if path.is_dir() and any(path.iterdir()):
                status = "[就緒]"
            elif path.is_dir():
                status = "[尚未建立]"
            else:
                status = "[尚未建立]"
        print(f"   {status:10s} {label}")

    print("------------------------------------------------------------------")
    if missing_required > 0:
        print(f"[警告] 有 {missing_required} 項必要前置資產缺失，請先補齊後再啟動團隊寫作。")
        return 1

    print("[成功] 必要基底資產已就緒，可執行 init 與藍圖設計（或直接 validate 既有藍圖）。")
    print("==================================================================")
    return 0


def cmd_init(args) -> int:
    """從範本複製初始化 02_notes/research_team_blueprint.md。"""
    root = find_workspace_root()
    template_path = (
        Path(__file__).resolve().parent.parent / "resources" / "team_blueprint_template.md"
    )
    target_path = root / "02_notes" / "research_team_blueprint.md"

    if not template_path.exists():
        print(f"[錯誤] 找不到團隊藍圖範本：{template_path}")
        return 1

    target_path.parent.mkdir(parents=True, exist_ok=True)
    if target_path.exists() and not args.force:
        print(f"[警告] 目標藍圖已存在：{target_path.relative_to(root)}")
        print("[指引] 為避免覆蓋既有設計，已保留原檔；若需強制重置，請加上 --force 參數。")
        return 1

    shutil.copy2(template_path, target_path)
    print("==================================================================")
    print("[成功] 已初始化研究團隊藍圖起始檔！")
    print(f"   * 輸出路徑 : {target_path.relative_to(root)}")
    print("[指引] 請依 PROJECT.md 與 examples/sample_team_blueprint.md 客製化填寫並清除「請填入」提示後，執行 validate 檢查。")
    print("==================================================================")
    return 0


def cmd_validate(args) -> int:
    """驗證團隊藍圖之 YAML Frontmatter、四大章節、角色權限互斥與治理關鍵字。"""
    root = find_workspace_root()
    bp_path = Path(args.blueprint_path)
    if not bp_path.is_absolute():
        bp_path = root / bp_path

    if not bp_path.exists():
        print(f"[錯誤] 找不到待驗證之團隊藍圖：{bp_path}")
        return 1

    content = bp_path.read_text(encoding="utf-8", errors="ignore")
    fm_values, errors = parse_frontmatter(content)
    warnings: List[str] = []

    if fm_values.get("type") and fm_values["type"] != "research_team_blueprint":
        errors.append(f"Frontmatter 欄位 type 應為 research_team_blueprint，目前為：{fm_values['type']}")

    if fm_values.get("agent_count"):
        if fm_values["agent_count"] != "4":
            errors.append(f"Frontmatter 欄位 agent_count 應為 4（人類 PI 不計入），目前為：{fm_values['agent_count']}")

    if fm_values.get("hitl_gates"):
        try:
            if int(fm_values["hitl_gates"]) < 2:
                errors.append(f"Frontmatter 欄位 hitl_gates 至少須為 2，目前為：{fm_values['hitl_gates']}")
        except ValueError:
            errors.append(f"Frontmatter 欄位 hitl_gates 須為整數，目前為：{fm_values['hitl_gates']}")

    if fm_values.get("created_date") == "YYYY-MM-DD":
        errors.append("Frontmatter 欄位 created_date 仍為佔位字 YYYY-MM-DD，請改為實際建檔日期。")

    for num, keyword in BLUEPRINT_SECTIONS:
        pattern = rf"^##\s*{num}\.\s*.*{re.escape(keyword)}.*"
        if not re.search(pattern, content, re.MULTILINE):
            errors.append(f"缺少第 {num} 節標準標題（需包含「## {num}. {keyword}」）")

    for role_label, kws in REQUIRED_ROLE_KEYWORDS:
        if not all(kw in content for kw in kws):
            errors.append(f"第 2 節角色名冊缺少 {role_label} 定義。")

    errors.extend(check_write_path_exclusivity(content))

    for kw in REQUIRED_GOVERNANCE_KEYWORDS:
        if kw not in content:
            errors.append(f"缺少必備治理關鍵字「{kw}」，請補充具體權限邊界或隔離／暫停規範。")

    if "請填入" in content:
        errors.append("偵測到未清除的範本佔位文字「請填入」，請完成所有客製化欄位填寫。")

    if "01_papers" in content and "唯讀" not in content:
        warnings.append("請確認文中已明確聲明所有 AI 代理對 01_papers/ 僅具唯讀權限。")

    print("\n==========================================")
    print(f"[檢查] 驗證多代理研究團隊藍圖：{bp_path.name}")
    print("==========================================")
    if errors:
        print(f"[FAIL] 驗證未通過！共發現 {len(errors)} 項規格或治理缺失：")
        for e in errors:
            print(f"   * {e}")
    else:
        print("[PASS] 格式與治理合規！已通過 research_team_blueprint Schema 檢驗！")
    if warnings:
        print(f"\n[WARN] 提醒事項 ({len(warnings)} 項)：")
        for w in warnings:
            print(f"   * {w}")
    return 0 if not errors else 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="多代理學術研究團隊前置盤點、藍圖初始化與合規驗證工具"
    )
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("check-inputs", help="盤點工作區前置研究資產完整性")

    init_p = subparsers.add_parser("init", help="初始化 02_notes/research_team_blueprint.md")
    init_p.add_argument("--force", action="store_true", help="若檔案已存在則強制覆蓋")

    val_p = subparsers.add_parser("validate", help="驗證團隊藍圖 Schema 與治理規範")
    val_p.add_argument(
        "blueprint_path",
        nargs="?",
        default="02_notes/research_team_blueprint.md",
        help="團隊藍圖檔案路徑",
    )

    args = parser.parse_args()
    if args.command == "check-inputs":
        return cmd_check_inputs(args)
    if args.command == "init":
        return cmd_init(args)
    if args.command == "validate":
        return cmd_validate(args)

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
