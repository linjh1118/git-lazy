# git-lazy

一键完成 git add + commit + push 的 CLI 工具，让你的 git 操作更简单。

## 功能特点

- 🚀 一键完成 add + commit + push
- 📝 支持自定义 commit message（默认使用时间戳）
- 📁 支持添加所有文件或指定文件
- 🎨 彩色输出，清晰展示执行状态
- ⚡ 提供短命令 `gl` 作为别名

## 安装

```bash
# 从源码安装
cd git-lazy
pip install .

# 开发模式安装（可编辑）
pip install -e .
```

## 使用方法

### 基本用法

```bash
# 添加已跟踪文件的更改 + commit（使用时间戳作为 message）
git-lazy

# 或使用短命令
gl
```

### 常用参数

| 参数 | 短参数 | 说明 |
|------|--------|------|
| `--message` | `-m` | 自定义 commit message |
| `--all` | `-a` | 添加所有文件（包括未跟踪的新文件） |
| `--push` | `-p` | commit 后自动 push |
| `--status` | `-s` | 只显示状态，不执行任何操作 |
| `--version` | `-v` | 显示版本号 |
| `--help` | `-h` | 显示帮助信息 |

### 使用示例

```bash
# 添加所有文件 + commit（时间戳）
git-lazy -a

# 自定义 commit message
git-lazy -m "feat: 添加新功能"

# 添加所有文件 + commit + push
git-lazy -a -p

# 自定义 message + push
git-lazy -m "fix: 修复 bug" -p

# 只添加指定文件
git-lazy file1.py file2.py

# 指定文件 + 自定义 message + push
git-lazy -m "update: 更新配置" -p config.py settings.py

# 查看当前状态
git-lazy -s
```

## 输出示例

```
==================================================
  git-lazy
==================================================

→ 当前状态:
 M README.md
 M src/main.py
?? new_file.txt

→ 添加所有文件...
✓ 文件已添加到暂存区
→ 提交更改: feat: 添加新功能
✓ 提交成功
→ 推送到远程 (分支: main)...
✓ 推送成功

✓ 完成！
```

## License

MIT
