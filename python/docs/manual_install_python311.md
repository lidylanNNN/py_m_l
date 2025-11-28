# 手动安装 Python 3.11 和卸载 Python 3.14 操作指南

## 📋 操作说明

由于公司电脑限制，以下操作需要**你手动在 CMD 中执行**。

我会提供：
- ✅ 详细的命令说明
- ✅ 每个命令的作用解释
- ✅ 预期输出结果
- ✅ 错误处理方法

---

## 第一步：检查当前状态

### 1.1 查看当前 Python 版本

**在 CMD 中执行：**
```cmd
python --version
```

**这行命令做什么？**
- 显示当前默认的 Python 版本
- 应该会显示 `Python 3.14.0`

**预期输出：**
```
Python 3.14.0
```

---

### 1.2 查看所有已安装的 Python 版本

**在 CMD 中执行：**
```cmd
py -0
```

**这行命令做什么？**
- 列出所有已安装的 Python 版本
- `-0` 表示列出所有版本

**预期输出：**
```
 -V:3.14 *        Python 3.14 (64-bit)
```

**说明：**
- `*` 表示这是默认版本
- 目前只有 Python 3.14

---

## 第二步：搜索 Python 3.11（确认可用）

### 2.1 搜索 Python 3.11

**在 CMD 中执行：**
```cmd
winget search Python.Python.3.11
```

**这行命令做什么？**
- 在 Windows 软件仓库中搜索 Python 3.11
- 确认是否有可用的版本

**预期输出：**
```
名称               ID                          版本        源
------------------------------------------------------------
Python 3.11.9     Python.Python.3.11         3.11.9150.0 winget
```

**如果搜索失败：**
- 可能 winget 不可用
- 可以尝试：`winget search python`（搜索所有 Python 版本）

---

## 第三步：安装 Python 3.11

### 3.1 执行安装命令

**在 CMD 中执行：**
```cmd
winget install Python.Python.3.11
```

**这行命令做什么？**
- 自动下载 Python 3.11 安装程序
- 运行安装程序
- 自动配置环境变量

**安装过程会显示：**
1. 下载进度（可能需要几分钟）
2. 安装进度
3. 完成提示

**预期输出（成功时）：**
```
已找到 Python 3.11.9 [Python.Python.3.11] 版本 3.11.9150.0
此应用程序由其所有者授权给你。
Microsoft 对第三方程序包不承担责任，也不向第三方程序包授予许可证。
正在下载...
已成功安装
```

**如果安装失败：**
- 可能需要管理员权限
- 解决方法：右键 CMD，选择"以管理员身份运行"

---

### 3.2 验证安装成功

**重要：关闭当前 CMD 窗口，重新打开一个新的 CMD 窗口！**

**为什么？**
- 环境变量在 CMD 启动时加载
- 新安装的 Python 需要新窗口才能识别

**在新 CMD 窗口中执行：**
```cmd
py -0
```

**预期输出（成功时）：**
```
 -V:3.11          Python 3.11 (64-bit)
 -V:3.14 *        Python 3.14 (64-bit)
```

**说明：**
- 现在有两个 Python 版本了
- `*` 还在 3.14 上（默认版本）
- 3.11 已经可以使用了

---

### 3.3 测试 Python 3.11 是否可用

**在 CMD 中执行：**
```cmd
py -3.11 --version
```

**这行命令做什么？**
- 使用 Python 3.11 显示版本号
- 确认 3.11 可以正常使用

**预期输出：**
```
Python 3.11.9
```

**如果显示错误：**
- 可能需要再等一会儿（安装还在配置中）
- 或者重启电脑（很少需要）

---

## 第四步：使用 Python 3.11 安装 pygame

### 4.1 安装 pygame

**在 CMD 中执行：**
```cmd
py -3.11 -m pip install pygame
```

**这行命令详细解释：**
- `py -3.11` = 使用 Python 3.11
- `-m pip` = 以模块方式运行 pip（Python 的包管理器）
- `install pygame` = 安装 pygame 库

**为什么用 `-m pip` 而不是直接 `pip`？**
- 确保使用的是 Python 3.11 的 pip
- 不会和 Python 3.14 的 pip 搞混

**安装过程会显示：**
- 下载进度
- 安装进度
- 完成提示

**预期输出（成功时）：**
```
Collecting pygame
  Downloading pygame-2.5.2-cp311-cp311-win_amd64.whl (10.2 MB)
     ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 10.2/10.2 MB 1.2 MB/s eta 0:00:00
Installing collected packages: pygame
Successfully installed pygame-2.5.2
```

**关键点：**
- 看到 `.whl` 文件 = 这是预编译包（不需要编译）
- `Successfully installed` = 安装成功

---

### 4.2 验证 pygame 安装成功

**在 CMD 中执行：**
```cmd
py -3.11 -c "import pygame; print(pygame.version.ver)"
```

**这行命令做什么？**
- `-c` = 执行一行 Python 代码
- `import pygame` = 导入 pygame 库
- `print(pygame.version.ver)` = 打印版本号

**预期输出：**
```
2.5.2
```

**如果显示错误：**
- 可能是安装不完整
- 重新执行安装命令

---

## 第五步：卸载 Python 3.14（可选）

### ⚠️ 重要提示

**在卸载前，请确认：**
1. ✅ Python 3.11 已经安装成功
2. ✅ pygame 已经可以在 Python 3.11 上使用
3. ✅ 你的项目代码已经保存（卸载不会删除代码文件）

**为什么说"可选"？**
- Windows 可以同时安装多个 Python 版本
- 它们互不干扰
- 如果你不确定，可以先保留 Python 3.14

---

### 5.1 查找 Python 3.14 的包名

**在 CMD 中执行：**
```cmd
winget list Python
```

**这行命令做什么？**
- 列出所有已安装的 Python 相关软件
- 找到 Python 3.14 的完整包名

**预期输出：**
```
名称               ID                          版本        可用    源
------------------------------------------------------------
Python 3.11.9     Python.Python.3.11         3.11.9150.0           winget
Python 3.14.0     Python.Python.3.14         3.14.0                winget
```

**说明：**
- 现在有两个 Python 版本
- 记下 Python 3.14 的 ID：`Python.Python.3.14`

---

### 5.2 卸载 Python 3.14

**在 CMD 中执行：**
```cmd
winget uninstall Python.Python.3.14
```

**这行命令做什么？**
- 卸载 Python 3.14
- 会提示确认（输入 `Y` 确认）

**预期输出：**
```
正在卸载...
已成功卸载
```

**如果提示找不到：**
- 可能包名不同
- 尝试：`winget uninstall "Python 3.14.0"`（使用显示的名称）

---

### 5.3 验证卸载成功

**重要：关闭当前 CMD 窗口，重新打开一个新的 CMD 窗口！**

**在新 CMD 窗口中执行：**
```cmd
py -0
```

**预期输出（成功时）：**
```
 -V:3.11 *        Python 3.11 (64-bit)
```

**说明：**
- 现在只有 Python 3.11 了
- `*` 移到了 3.11 上（现在是默认版本）

---

### 5.4 确认 Python 3.14 已卸载

**在 CMD 中执行：**
```cmd
py -3.14 --version
```

**预期输出（成功卸载时）：**
```
Python was not found; run without arguments to install from the Microsoft Store, or disable this shortcut from Settings > Manage App Execution Aliases.
```

**这说明 Python 3.14 已经被成功卸载了。**

---

## 第六步：测试游戏是否可以运行

### 6.1 切换到项目目录

**在 CMD 中执行：**
```cmd
cd /d D:\learning_file\python
```

**这行命令做什么？**
- `cd` = 切换目录（Change Directory）
- `/d` = 同时切换驱动器（如果需要）
- `D:\learning_file\python` = 你的项目路径

**预期输出：**
- 提示符会变成：`D:\learning_file\python>`

---

### 6.2 运行游戏

**在 CMD 中执行：**
```cmd
py -3.11 main.py
```

**或者（如果 Python 3.11 是默认版本）：**
```cmd
python main.py
```

**预期结果：**
- 游戏窗口应该会打开
- 可以用方向键或 WASD 控制飞机
- 空格键发射子弹

**如果报错：**
- 检查 pygame 是否安装成功
- 检查代码是否有语法错误

---

## 📝 完整操作清单（复制粘贴版）

### 安装 Python 3.11

```cmd
REM 1. 检查当前版本
python --version
py -0

REM 2. 搜索 Python 3.11
winget search Python.Python.3.11

REM 3. 安装 Python 3.11
winget install Python.Python.3.11

REM 4. 关闭 CMD，重新打开，然后验证
py -0
py -3.11 --version

REM 5. 安装 pygame
py -3.11 -m pip install pygame

REM 6. 验证 pygame
py -3.11 -c "import pygame; print(pygame.version.ver)"
```

### 卸载 Python 3.14（可选）

```cmd
REM 1. 查找 Python 3.14
winget list Python

REM 2. 卸载 Python 3.14
winget uninstall Python.Python.3.14

REM 3. 关闭 CMD，重新打开，然后验证
py -0
py -3.14 --version
```

**注意：** `REM` 是注释，可以不用输入，直接执行命令即可。

---

## ❓ 常见问题

### Q1: winget 命令找不到怎么办？

**可能的原因：**
- Windows 版本太旧（需要 Windows 10 1809+ 或 Windows 11）
- winget 没有启用

**解决方法：**
1. 更新 Windows 到最新版本
2. 或者手动下载 Python 3.11 安装程序：
   - 访问：https://www.python.org/downloads/
   - 下载 Python 3.11.9
   - 运行安装程序，**记得勾选 "Add Python to PATH"**

### Q2: 安装需要管理员权限怎么办？

**解决方法：**
1. 右键点击 CMD 图标
2. 选择"以管理员身份运行"
3. 然后再执行安装命令

### Q3: 安装后还是找不到 Python 3.11？

**解决方法：**
1. **关闭 CMD 窗口，重新打开**（最重要！）
2. 如果还是不行，重启电脑
3. 检查环境变量是否添加成功

### Q4: 卸载 Python 3.14 会影响我的代码吗？

**不会！**
- 你的代码文件在 `D:\learning_file\python`，不会被删除
- 只是 Python 3.14 程序本身被卸载
- 代码文件完全不受影响

### Q5: 可以保留两个 Python 版本吗？

**可以！**
- Windows 支持同时安装多个 Python 版本
- 它们互不干扰
- 使用 `py -3.11` 就是用 3.11
- 使用 `py -3.14` 就是用 3.14

**建议：**
- 如果不确定，可以先保留 Python 3.14
- 等确认 Python 3.11 和 pygame 都正常工作了，再卸载 3.14

---

## ✅ 操作完成后的检查清单

完成所有操作后，请确认：

- [ ] Python 3.11 已安装（`py -3.11 --version` 显示版本号）
- [ ] pygame 已安装（`py -3.11 -c "import pygame; print(pygame.version.ver)"` 显示版本号）
- [ ] 游戏可以运行（`py -3.11 main.py` 能打开游戏窗口）
- [ ] （可选）Python 3.14 已卸载（`py -0` 只显示 3.11）

如果所有项目都打勾，说明操作成功！🎉




