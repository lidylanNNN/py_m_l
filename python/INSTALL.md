# 安装指南

## Windows 安装 Pygame 的几种方法

### 方法一：使用预编译的 wheel 包（推荐）

如果直接 `pip install pygame` 失败，可以尝试：

```bash
# 升级 pip
python -m pip install --upgrade pip

# 安装 pygame（不指定版本，让 pip 自动选择预编译版本）
pip install pygame
```

### 方法二：使用预编译的 wheel 文件

如果方法一仍然失败，可以手动下载预编译的 wheel 文件：

1. 访问 [Pygame 官方下载页面](https://www.pygame.org/download.shtml)
2. 或者访问 [PyPI pygame 页面](https://pypi.org/project/pygame/#files)
3. 下载对应你 Python 版本和系统架构的 `.whl` 文件
   - 例如：`pygame-2.5.2-cp39-cp39-win_amd64.whl` (Python 3.9, 64位)
4. 使用 pip 安装下载的 wheel 文件：
```bash
pip install pygame-2.5.2-cp39-cp39-win_amd64.whl
```

### 方法三：安装 Microsoft C++ 构建工具

如果必须从源码构建，需要安装 Visual Studio Build Tools：

1. 下载并安装 [Microsoft C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/)
2. 在安装时选择 "C++ 生成工具" 工作负载
3. 重新运行 `pip install pygame`

### 方法四：使用 conda（如果使用 Anaconda/Miniconda）

```bash
conda install -c conda-forge pygame
```

### 方法五：使用较旧但稳定的版本

如果新版本有问题，可以尝试安装较旧的稳定版本：

```bash
pip install pygame==2.1.0
```

## 验证安装

安装完成后，运行以下命令验证：

```python
python -c "import pygame; print(pygame.version.ver)"
```

如果成功输出版本号（如 `2.5.2`），说明安装成功！

## Python 3.12+ 用户特别注意

如果你使用的是 **Python 3.12 或更高版本**（特别是 Python 3.14），遇到以下错误：

```
ModuleNotFoundError: No module named 'setuptools._distutils.msvccompiler'
```

**原因**：Python 3.12+ 移除了 `distutils` 模块，pygame 的构建脚本需要更新。

**解决方案**：
1. **先尝试安装 setuptools**：
   ```bash
   pip install setuptools
   pip install pygame
   ```

2. **如果还是失败，强烈建议使用 Python 3.11**：
   - Python 3.11 是 pygame 支持最好的版本
   - 有大量预编译包，无需编译
   - 下载地址：https://www.python.org/downloads/

3. **详细解决方案请查看**：[docs/python314_fix.md](docs/python314_fix.md)

## 常见问题

### Q: 提示 "Microsoft Visual C++ 14.0 or greater is required"
A: 需要安装 Visual Studio Build Tools（见方法三）

### Q: 提示 SDL2 相关错误
A: 尝试使用预编译的 wheel 包（方法一或方法二），避免从源码构建

### Q: 提示 "ModuleNotFoundError: No module named 'setuptools._distutils.msvccompiler'"
A: 这是 Python 3.12+ 的问题，请查看上面的 "Python 3.12+ 用户特别注意" 部分

### Q: pip 版本太旧
A: 先升级 pip：`python -m pip install --upgrade pip`

## 推荐方案

对于 Windows 用户，**强烈推荐使用方法一**：
1. 确保 pip 是最新版本
2. 直接 `pip install pygame`，pip 会自动选择预编译的 wheel 包

如果仍然失败，可以尝试方法二，手动下载对应版本的 wheel 文件。

