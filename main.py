import argparse
import json
import os
import shutil
import subprocess


def inspect_paths(entries):
    seen, issues = set(), []
    for entry in entries:
        path = os.path.expandvars(entry.strip('"'))
        key = os.path.normcase(os.path.abspath(path))
        if key in seen:
            issues.append(f"重复目录 {entry}")
        elif not path or not os.path.isdir(path):
            issues.append(f"空或无效目录 {entry}")
        seen.add(key)
    return issues


def version(tool):
    exe = shutil.which(tool)
    if not exe:
        return "未找到"
    try:
        result = subprocess.run([exe, "-version" if tool == "java" else "--version"],
                                capture_output=True, timeout=4, text=True, errors="replace")
        lines = (result.stdout or result.stderr).splitlines()
        return lines[0] if lines and not result.returncode else "版本检测失败"
    except (OSError, subprocess.TimeoutExpired):
        return "无法运行或超时"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    tools = {name: version(name) for name in ("python", "git", "node", "java", "go", "rustc")}
    issues = inspect_paths(os.getenv("PATH", "").split(os.pathsep))
    if args.json:
        print(json.dumps(dict(tools=tools, issues=issues), ensure_ascii=False, indent=2))
    else:
        for name, value in tools.items():
            print(f"{name:10} {value}")
        print("PATH", *issues or ["未发现重复或无效目录"], sep="\n  ")
