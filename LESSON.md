# EnvDoctor 源码实验课

## 先做一次预测

运行 python -c "from main import inspect_paths; print(inspect_paths(['.', '.']))"。你应该只看到第二次出现的目录被标为重复。

## 沿着代码找答案

打开 **main.py → inspect_paths / version**，先找到处理输入的函数，再观察返回值。

路径先变为绝对路径，再按系统规则规范大小写。集合查找平均只需常数时间，所以处理 n 个条目通常需要线性时间。version 用子进程调用版本命令，超时和未安装是不同结果。

## 动手验证

给 inspect_paths 加一条测试，比较 . 与 ./。再想想软链接指向相同目录时为什么可能漏报。无需更改系统 PATH。

## 检查改动

在项目根目录运行 `python -m unittest`。写下预期结果、实际结果和能解释差异的那一行代码。

## 从源码自行打包

在 Windows 项目目录运行以下命令。

```powershell
python -m pip install pyinstaller==6.22.3
python -m PyInstaller --onefile --name EnvDoctor --windowed gui.py
```

发布文件的 SHA-256 为 `5192a80fcc96abade62e5c6bc65ffd5d3d0759986a8058ca1ede1dadc89dbfa7`。本地重建的二进制哈希可能不同。
