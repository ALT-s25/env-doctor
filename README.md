# EnvDoctor

[下载 Windows x64 免安装版](https://github.com/ALT-s25/env-doctor/releases/download/v0.3.0/EnvDoctor.exe) · [打开源码实验课](LESSON.md)

双击启动。程序未签名。下文中 Python 安装步骤仅用于源码版。

检查本机开发工具的可用性、重复 PATH 条目与不存在的目录。只读诊断，支持 JSON。

## 打开桌面版

安装含 Tkinter 的 Python 3.10 或更新版本。点击仓库右上方 **Code → Download ZIP**，解压后双击 **start.cmd**。也可以在项目目录运行 `python gui.py`。

## 第一次使用

点击开始检查。先看 Python 一行，再看底部 PATH。出现「未找到」只表示当前环境找不到命令。无需安装所有列出的工具。



示例输出（实际内容取决于本机）

```text
python     Python 3.12.0
git        git version 2.45.0
PATH
  未发现重复或无效目录
```

装过工具仍未找到？重新打开终端后再运行。试着用 inspect_paths([".", "."]) 验证为什么第二项会被标记为重复。

## 代码如何工作

shutil.which 从 PATH 寻找可执行文件，subprocess.run 获取版本号。inspect_paths 规范化路径，用集合记录已见目录。重复项通常不影响运行，程序不会自动删除它们。

## 使用

`python main.py` 输出体检报告。`python main.py --json` 用于脚本集成。仅在可信环境运行，会调用 PATH 中的版本命令。分享前检查路径中的个人信息。

## 测试

使用 Python 3.10+，无需第三方依赖。运行 `python -m unittest`。
