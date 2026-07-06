#!/usr/bin/env python3
"""セルフチェック: 構造検証・整合性チェック・ナレッジ品質チェックの機械検証部分"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "security-assessment"
results = []  # (check_id, target, PASS/FAIL, detail)


def check(check_id, target, ok, detail=""):
    results.append((check_id, target, "PASS" if ok else "FAIL", detail))


def parse_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        return None
    fm = {}
    # 簡易 YAML パース(key: value 形式のトップレベルのみ)
    for line in m.group(1).splitlines():
        if re.match(r"^[A-Za-z_-]+:", line):
            key, _, val = line.partition(":")
            fm[key.strip()] = val.strip()
    return fm


# ---- 1. 構造検証: frontmatter ----
skill_files = sorted(PLUGIN.glob("skills/*/SKILL.md"))
check("S1", "skills/*/SKILL.md", len(skill_files) == 10, f"検出 {len(skill_files)} 件(期待 10)")
for f in skill_files:
    fm = parse_frontmatter(f)
    rel = f.relative_to(ROOT)
    if fm is None:
        check("S1", str(rel), False, "frontmatter なし")
        continue
    ok = bool(fm.get("name")) and bool(fm.get("description"))
    check("S1", str(rel), ok, f"name={bool(fm.get('name'))}, description={bool(fm.get('description'))}")
    # name とディレクトリ名の一致
    check("S1b", str(rel), fm.get("name") == f.parent.name, f"name={fm.get('name')} dir={f.parent.name}")

cmd_files = sorted(PLUGIN.glob("commands/*.md"))
check("S2", "commands/*.md", len(cmd_files) == 7, f"検出 {len(cmd_files)} 件(期待 7)")
for f in cmd_files:
    fm = parse_frontmatter(f)
    rel = f.relative_to(ROOT)
    check("S2", str(rel), fm is not None and bool(fm.get("description")), "description 空/なし" if not fm or not fm.get("description") else "")

agent_files = sorted(PLUGIN.glob("agents/*.md"))
check("S3", "agents/*.md", len(agent_files) >= 1, f"検出 {len(agent_files)} 件")
for f in agent_files:
    fm = parse_frontmatter(f)
    rel = f.relative_to(ROOT)
    ok = fm is not None and bool(fm.get("name")) and bool(fm.get("description"))
    check("S3", str(rel), ok)

# ---- 1b. マニフェストの JSON 妥当性と必須フィールド ----
try:
    mp = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    ok = bool(mp.get("name")) and bool(mp.get("owner", {}).get("name")) and isinstance(mp.get("plugins"), list)
    check("S4", ".claude-plugin/marketplace.json", ok, "必須: name/owner.name/plugins")
    entry = mp["plugins"][0]
    check("S4", "marketplace plugins[0]", entry.get("name") == "security-assessment" and str(entry.get("source", "")).startswith("./"), f"name={entry.get('name')}, source={entry.get('source')}")
except Exception as e:
    check("S4", "marketplace.json", False, str(e))
try:
    pj = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())
    check("S5", "plugin.json", pj.get("name") == "security-assessment" and bool(pj.get("description")), f"name={pj.get('name')}")
except Exception as e:
    check("S5", "plugin.json", False, str(e))

# ---- 3. 整合性: docs 内の相対リンク切れ ----
md_files = list(ROOT.glob("*.md")) + list((ROOT / "docs").glob("*.md")) + [PLUGIN / "README.md"]
for f in md_files:
    text = f.read_text(encoding="utf-8")
    for m in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", text):
        link = m.group(1)
        if link.startswith(("http://", "https://", "#", "mailto:")):
            continue
        target = (f.parent / link.split("#")[0]).resolve()
        check("C1", f"{f.relative_to(ROOT)} -> {link}", target.exists(), "リンク先なし" if not target.exists() else "")

# ---- 3b. README ツリーと実ツリーの一致(ツリー内のパス片が実在するか) ----
readme = (ROOT / "README.md").read_text(encoding="utf-8")
tree_block = re.search(r"```txt\n(security-asses?sment/.*?)```", readme, re.DOTALL)
if tree_block:
    expects = [
        ".claude-plugin/marketplace.json",
        "docs",
        "plugins/security-assessment/.claude-plugin/plugin.json",
        "plugins/security-assessment/commands/start.md",
        "plugins/security-assessment/commands/status.md",
        "plugins/security-assessment/commands/phase0.md",
        "plugins/security-assessment/commands/phase4.md",
        "plugins/security-assessment/agents/vendor-researcher.md",
        "plugins/security-assessment/skills/phase0-screening",
        "plugins/security-assessment/skills/phase1-initial-assessment",
        "plugins/security-assessment/skills/phase2-risk-analysis",
        "plugins/security-assessment/skills/phase3-treatment-review",
        "plugins/security-assessment/skills/phase4-approval-monitoring",
        "plugins/security-assessment/skills/knowledge-risk-model",
        "plugins/security-assessment/skills/knowledge-llm-threats",
        "plugins/security-assessment/skills/knowledge-agentic-threats",
        "plugins/security-assessment/skills/knowledge-certifications",
        "plugins/security-assessment/skills/knowledge-evidence-tiers",
        "plugins/security-assessment/README.md",
    ]
    for p in expects:
        check("C2", p, (ROOT / p).exists(), "実ファイル/ディレクトリなし")
    # 逆方向: my-plugin の残骸がないか
    check("C2", "README ツリーに my-plugin が残っていない", "my-plugin" not in readme)
else:
    check("C2", "README ディレクトリツリー", False, "```txt ブロックが見つからない")

# ---- 3c. Phase/Step 番号の齟齬(全ファイルで Step 定義がREADMEと同一の割当か) ----
step_phase = {"0a": 0, "0b": 0, "1": 1, "2": 1, "3": 2, "4a": 2, "4b": 2, "5": 3, "6": 3, "7": 3, "8": 4, "9": 4}
phase_steps = {}
for s, p in step_phase.items():
    phase_steps.setdefault(p, []).append(s)
skill_of_phase = {
    0: "phase0-screening", 1: "phase1-initial-assessment", 2: "phase2-risk-analysis",
    3: "phase3-treatment-review", 4: "phase4-approval-monitoring",
}
for p, skill in skill_of_phase.items():
    text = (PLUGIN / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    for s in phase_steps[p]:
        found = re.search(rf"## Step {re.escape(s)}[:：]", text) or re.search(rf"Step {re.escape(s)}[（(:]", text)
        check("C3", f"{skill}: Step {s} の定義", bool(found), "見出しなし")

# ---- 4. ナレッジ品質: 出典 URL・参照日・未検証 ----
knowledge = [d for d in (PLUGIN / "skills").iterdir() if d.name.startswith("knowledge-")]
for d in sorted(knowledge):
    text = (d / "SKILL.md").read_text(encoding="utf-8")
    check("K1", f"{d.name}: 出典 URL あり", "https://" in text)
    check("K1", f"{d.name}: 参照日あり", "参照日" in text and "2026-07-06" in text)
    has_unverified_or_note = ("未検証" in text) or ("転載ではない" in text and d.name in ("knowledge-evidence-tiers",))
    check("K1", f"{d.name}: 未検証事項の明示", has_unverified_or_note)

# ---- 成果物パス規約の統一(docs/security-review/ と memory/) ----
for skill in skill_of_phase.values():
    text = (PLUGIN / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    check("C4", f"{skill}: docs/security-review/ 規約", "docs/security-review/" in text)
    check("C4", f"{skill}: memory/ 規約", "memory/security-assessment/" in text)

# ---- 出力 ----
fails = [r for r in results if r[2] == "FAIL"]
print(f"総チェック数: {len(results)} / PASS: {len(results) - len(fails)} / FAIL: {len(fails)}\n")
for cid, target, status, detail in results:
    if status == "FAIL":
        print(f"  [FAIL] {cid} {target} — {detail}")
if not fails:
    print("全項目 PASS")
sys.exit(1 if fails else 0)
