#!/usr/bin/env python3
"""ChipSkills installer — install embedded-development skills into your AI coding agent.

Zero dependencies (Python 3.9+ standard library only).

CLI:
    python installer.py list
    python installer.py install --preset stm32 --target claude
    python installer.py install --skills stm32,keil --dest ~/.claude/skills --dry-run
    python installer.py uninstall --target claude
    python installer.py gui          # desktop window (default when run with no args)

Safety: existing skill folders are backed up before being replaced, and every
install is recorded in <dest>/.chipskills.json so uninstall only removes
what ChipSkills put there.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CATALOG_PATH = ROOT / "catalog.json"
MANIFEST_NAME = ".chipskills.json"
BACKUP_DIR_NAME = ".chipskills-backup"

TARGETS = {
    "claude": Path.home() / ".claude" / "skills",
    "kilo": Path.home() / ".claude" / "skills",  # Kilo shares Claude Code's skills dir
    "codex": Path.home() / ".codex" / "skills",
}


def load_catalog() -> dict:
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def resolve_dest(target: str | None, dest: str | None) -> Path:
    if dest:
        return Path(dest).expanduser()
    if target in TARGETS:
        return TARGETS[target]
    raise SystemExit("Specify --target {claude,kilo,codex} or --dest PATH")


def resolve_skills(catalog: dict, preset: str | None, skills: str | None) -> list[str]:
    known = {s["name"] for s in catalog["skills"]}
    if skills:
        names = [s.strip() for s in skills.split(",") if s.strip()]
    elif preset:
        if preset not in catalog["presets"]:
            raise SystemExit(
                f"Unknown preset '{preset}'. Available: {', '.join(catalog['presets'])}"
            )
        names = list(catalog["presets"][preset]["skills"])
    else:
        raise SystemExit("Specify --preset NAME or --skills a,b,c (see: installer.py list)")
    unknown = [n for n in names if n not in known]
    if unknown:
        raise SystemExit(f"Unknown skill(s): {', '.join(unknown)}")
    return names


def install(names: list[str], dest: Path, dry_run: bool = False) -> list[str]:
    """Copy skill folders into dest, backing up anything replaced. Returns installed names."""
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    installed: list[str] = []
    for name in names:
        src = ROOT / "skills" / name
        if not (src / "SKILL.md").exists():
            raise SystemExit(f"Skill folder missing: {src}")
        target_dir = dest / name
        action = "replace (backup first)" if target_dir.exists() else "install"
        print(f"  {action}: {name} -> {target_dir}")
        if dry_run:
            installed.append(name)
            continue
        dest.mkdir(parents=True, exist_ok=True)
        if target_dir.exists():
            backup = dest / BACKUP_DIR_NAME / stamp / name
            backup.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(target_dir), str(backup))
        shutil.copytree(src, target_dir)
        installed.append(name)

    if not dry_run:
        manifest_path = dest / MANIFEST_NAME
        manifest = {"installed": [], "history": []}
        if manifest_path.exists():
            try:
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                pass
        merged = sorted(set(manifest.get("installed", [])) | set(installed))
        manifest["installed"] = merged
        manifest.setdefault("history", []).append(
            {"at": stamp, "skills": installed, "backup": f"{BACKUP_DIR_NAME}/{stamp}"}
        )
        manifest_path.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    return installed


def uninstall(dest: Path, dry_run: bool = False) -> list[str]:
    manifest_path = dest / MANIFEST_NAME
    if not manifest_path.exists():
        print(f"Nothing recorded by ChipSkills in {dest}; nothing to uninstall.")
        return []
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    removed: list[str] = []
    for name in manifest.get("installed", []):
        target_dir = dest / name
        print(f"  remove: {target_dir}")
        if not dry_run and target_dir.exists():
            shutil.rmtree(target_dir)
        removed.append(name)
    if not dry_run:
        manifest_path.unlink(missing_ok=True)
        print(f"Backups (if any) kept in {dest / BACKUP_DIR_NAME}")
    return removed


def cmd_list(catalog: dict) -> None:
    print("Presets (pick one, get the whole pack):")
    for key, preset in catalog["presets"].items():
        print(f"  {key:<8} {preset['title']:<28} {', '.join(preset['skills'])}")
    print("\nSkills:")
    for skill in catalog["skills"]:
        print(f"  {skill['name']:<20} {skill['description']}")


def run_gui(catalog: dict) -> int:
    try:
        import tkinter as tk
        from tkinter import messagebox, ttk
    except ImportError:
        print("tkinter not available; use the CLI instead (installer.py --help).")
        return 1

    root = tk.Tk()
    root.title("ChipSkills — Embedded AI Skills Installer")
    root.geometry("640x560")
    root.minsize(560, 480)

    ttk.Label(root, text="ChipSkills", font=("Segoe UI", 20, "bold")).pack(anchor="w", padx=16, pady=(14, 0))
    ttk.Label(root, text="Teach your AI coding agent embedded development. Pick a pack, click install.",
              wraplength=600).pack(anchor="w", padx=16, pady=(2, 10))

    ttk.Label(root, text="Install into:").pack(anchor="w", padx=16)
    target_var = tk.StringVar(value="claude")
    target_row = ttk.Frame(root)
    target_row.pack(anchor="w", padx=16, pady=4)
    for label, value in [("Claude Code / Kilo", "claude"), ("Codex", "codex")]:
        ttk.Radiobutton(target_row, text=label, value=value, variable=target_var).pack(side="left", padx=(0, 14))

    ttk.Label(root, text="Skill pack:").pack(anchor="w", padx=16, pady=(10, 0))
    preset_keys = list(catalog["presets"])
    preset_var = tk.StringVar(value="stm32")
    checks: dict[str, tk.BooleanVar] = {}

    list_frame = ttk.Frame(root)
    list_frame.pack(fill="both", expand=True, padx=16, pady=6)
    canvas = tk.Canvas(list_frame, highlightthickness=0)
    scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=canvas.yview)
    inner = ttk.Frame(canvas)
    inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=inner, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    for skill in catalog["skills"]:
        var = tk.BooleanVar(value=False)
        checks[skill["name"]] = var
        ttk.Checkbutton(inner, text=f"{skill['name']} — {skill['description']}",
                        variable=var).pack(anchor="w", pady=1)

    def apply_preset(*_args):
        chosen = set(catalog["presets"][preset_var.get()]["skills"])
        for name, var in checks.items():
            var.set(name in chosen)

    preset_row = ttk.Frame(root)
    preset_row.pack(anchor="w", padx=16)
    combo = ttk.Combobox(preset_row, textvariable=preset_var, values=preset_keys,
                         state="readonly", width=16)
    combo.pack(side="left")
    combo.bind("<<ComboboxSelected>>", apply_preset)
    apply_preset()

    status = ttk.Label(root, text="", wraplength=600)
    status.pack(anchor="w", padx=16, pady=(8, 0))

    def do_install():
        names = [n for n, v in checks.items() if v.get()]
        if not names:
            messagebox.showwarning("ChipSkills", "Select at least one skill.")
            return
        dest = TARGETS[target_var.get()]
        try:
            install(names, dest)
        except Exception as exc:  # surface, don't crash the window
            messagebox.showerror("ChipSkills", str(exc))
            return
        status.config(text=f"Installed {len(names)} skill(s) into {dest}. "
                           "Restart your agent, then just describe your board/task.")
        messagebox.showinfo("ChipSkills", f"Done — {len(names)} skill(s) installed.")

    def do_uninstall():
        dest = TARGETS[target_var.get()]
        removed = uninstall(dest)
        status.config(text=f"Removed {len(removed)} skill(s) from {dest}." if removed
                      else f"Nothing installed by ChipSkills in {dest}.")

    btn_row = ttk.Frame(root)
    btn_row.pack(anchor="e", padx=16, pady=12)
    ttk.Button(btn_row, text="Uninstall", command=do_uninstall).pack(side="left", padx=(0, 8))
    ttk.Button(btn_row, text="Install", command=do_install).pack(side="left")

    root.mainloop()
    return 0


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    catalog = load_catalog()
    if not argv:
        return run_gui(catalog)

    parser = argparse.ArgumentParser(prog="installer.py", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="list presets and skills")
    sub.add_parser("gui", help="open the desktop installer window")

    p_install = sub.add_parser("install", help="install a preset or selected skills")
    p_install.add_argument("--preset", help="preset name (see list)")
    p_install.add_argument("--skills", help="comma-separated skill names")
    p_install.add_argument("--target", choices=sorted(TARGETS), help="agent to install into")
    p_install.add_argument("--dest", help="custom destination folder")
    p_install.add_argument("--dry-run", action="store_true", help="show what would happen")

    p_uninstall = sub.add_parser("uninstall", help="remove skills ChipSkills installed")
    p_uninstall.add_argument("--target", choices=sorted(TARGETS))
    p_uninstall.add_argument("--dest", help="custom destination folder")
    p_uninstall.add_argument("--dry-run", action="store_true")

    args = parser.parse_args(argv)
    if args.command == "list":
        cmd_list(catalog)
    elif args.command == "gui":
        return run_gui(catalog)
    elif args.command == "install":
        names = resolve_skills(catalog, args.preset, args.skills)
        dest = resolve_dest(args.target, args.dest)
        print(f"{'Would install' if args.dry_run else 'Installing'} {len(names)} skill(s) into {dest}:")
        install(names, dest, dry_run=args.dry_run)
        if not args.dry_run:
            print("Done. Restart your agent, then describe your board and task.")
    elif args.command == "uninstall":
        dest = resolve_dest(args.target, args.dest)
        uninstall(dest, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
