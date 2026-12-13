# EnvDoctor

检查本机开发工具的可用性、重复 PATH 条目与不存在的目录。只读诊断，支持 JSON。

## 使用

`python main.py` 输出体检报告。`python main.py --json` 用于脚本集成。仅在可信环境运行，会调用 PATH 中的版本命令。分享前检查路径中的个人信息。

## 测试

使用 Python 3.10+，无需第三方依赖。运行 `python -m unittest`。
