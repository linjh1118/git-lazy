#!/usr/bin/env python3
"""
git-lazy: 一键完成 git add + commit + push

主要功能：
1. 自动执行 git add（支持指定文件或全部文件）
2. 自动 commit（支持自定义 message，默认用时间戳）
3. 可选 push 到远程仓库
4. 彩色输出，清晰展示执行状态
"""

import argparse
import subprocess
import sys
from datetime import datetime


# 颜色定义
class Colors:
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    BOLD = "\033[1m"
    END = "\033[0m"


def print_success(msg):
    print(f"{Colors.GREEN}✓ {msg}{Colors.END}")


def print_info(msg):
    print(f"{Colors.BLUE}→ {msg}{Colors.END}")


def print_warning(msg):
    print(f"{Colors.YELLOW}⚠ {msg}{Colors.END}")


def print_error(msg):
    print(f"{Colors.RED}✗ {msg}{Colors.END}")


def print_header(msg):
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*50}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}  {msg}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'='*50}{Colors.END}\n")


def run_command(cmd, capture=False):
    """执行 shell 命令，返回 (success, output)"""
    try:
        if capture:
            result = subprocess.run(
                cmd, shell=True, capture_output=True, text=True, check=True
            )
            return True, result.stdout.strip()
        else:
            result = subprocess.run(cmd, shell=True, check=True)
            return True, ""
    except subprocess.CalledProcessError as e:
        if capture:
            return False, e.stderr.strip() if e.stderr else str(e)
        return False, str(e)


def check_git_repo():
    """检查当前目录是否是 git 仓库"""
    success, _ = run_command("git rev-parse --git-dir", capture=True)
    return success


def get_current_branch():
    """获取当前分支名"""
    success, branch = run_command("git branch --show-current", capture=True)
    return branch if success else "unknown"


def has_changes():
    """检查是否有需要提交的更改"""
    success, status = run_command("git status --porcelain", capture=True)
    return success and len(status) > 0


def git_add(all_files=False, files=None):
    """执行 git add"""
    if all_files:
        print_info("添加所有文件...")
        cmd = "git add -A"
    elif files:
        print_info(f"添加文件: {', '.join(files)}")
        cmd = f"git add {' '.join(files)}"
    else:
        print_info("添加已跟踪文件的更改...")
        cmd = "git add -u"

    success, output = run_command(cmd)
    if success:
        print_success("文件已添加到暂存区")
    else:
        print_error(f"添加文件失败: {output}")
    return success


def git_commit(message=None):
    """执行 git commit"""
    if message is None:
        message = datetime.now().strftime("auto commit: %Y-%m-%d %H:%M:%S")

    print_info(f"提交更改: {message}")

    # 使用 subprocess 直接传递参数，避免 shell 转义问题
    try:
        subprocess.run(["git", "commit", "-m", message], check=True)
        print_success("提交成功")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"提交失败: {e}")
        return False


def git_push():
    """执行 git push"""
    branch = get_current_branch()
    print_info(f"推送到远程 (分支: {branch})...")

    success, output = run_command("git push")
    if success:
        print_success("推送成功")
    else:
        # 尝试设置上游分支
        print_warning("尝试设置上游分支...")
        success, output = run_command(f"git push --set-upstream origin {branch}")
        if success:
            print_success("推送成功（已设置上游分支）")
        else:
            print_error(f"推送失败: {output}")
    return success


def show_status():
    """显示当前 git 状态摘要"""
    print_info("当前状态:")
    run_command("git status -s")


def main():
    parser = argparse.ArgumentParser(
        prog="git-lazy",
        description="一键完成 git add + commit + push",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  git-lazy                     # add -u + commit (时间戳)
  git-lazy -a                  # add -A + commit (时间戳)
  git-lazy -m "feat: new"      # add -u + commit with message
  git-lazy -a -p               # add -A + commit + push
  git-lazy -m "fix bug" -p     # add -u + commit with message + push
  git-lazy file1.py file2.py   # add 指定文件 + commit
        """,
    )

    parser.add_argument(
        "-m", "--message",
        type=str,
        default=None,
        help="commit message (默认: 时间戳)"
    )

    parser.add_argument(
        "-a", "--all",
        action="store_true",
        help="添加所有文件 (git add -A)，包括未跟踪的新文件"
    )

    parser.add_argument(
        "-p", "--push",
        action="store_true",
        help="commit 后自动 push"
    )

    parser.add_argument(
        "-s", "--status",
        action="store_true",
        help="只显示状态，不执行任何操作"
    )

    parser.add_argument(
        "files",
        nargs="*",
        help="要添加的文件列表（可选）"
    )

    parser.add_argument(
        "-v", "--version",
        action="version",
        version="%(prog)s 1.0.0"
    )

    args = parser.parse_args()

    # 检查是否在 git 仓库中
    if not check_git_repo():
        print_error("当前目录不是 git 仓库！")
        sys.exit(1)

    print_header("git-lazy")

    # 只显示状态
    if args.status:
        show_status()
        sys.exit(0)

    # 检查是否有更改
    if not has_changes():
        print_warning("没有需要提交的更改")
        sys.exit(0)

    # 显示当前状态
    show_status()
    print()

    # 执行 git add
    if args.files:
        success = git_add(files=args.files)
    else:
        success = git_add(all_files=args.all)

    if not success:
        sys.exit(1)

    # 执行 git commit
    success = git_commit(message=args.message)
    if not success:
        sys.exit(1)

    # 执行 git push（如果指定了 -p 参数）
    if args.push:
        success = git_push()
        if not success:
            sys.exit(1)

    print()
    print_success("完成！")


if __name__ == "__main__":
    main()
