# CMD 命令行基础教程（超详细版）

## 📚 什么是 CMD？

### 用最简单的话解释

**CMD（命令提示符）** = 一个黑色的窗口，你可以用文字命令来控制电脑

**为什么需要 CMD？**
- 图形界面（鼠标点击）虽然简单，但有些操作用命令更快
- 程序员经常用命令行，因为可以自动化操作
- 安装软件、管理文件、运行程序都可以用命令

**简单比喻：**
- 图形界面 = 遥控器（按按钮）
- 命令行 = 直接说话控制（说命令）

---

## 🎯 最常用的 CMD 命令（每个都详细解释）

### 1. `cd` - 切换目录（进入文件夹）

#### 基本用法
```cmd
cd 文件夹路径
```

#### 详细解释

**`cd` 是什么意思？**
- `cd` = Change Directory（改变目录）
- **目录** = 文件夹（在命令行里叫"目录"）

**为什么需要切换目录？**
- 就像你在文件管理器里双击文件夹进入一样
- 命令行默认在某个位置，你需要"进入"到你想要的位置

#### 实际例子

```cmd
# 进入 D 盘
cd D:\

# 进入你的项目文件夹
cd D:\learning_file\python

# 回到上一级文件夹
cd ..

# 回到根目录（当前盘的根）
cd \
```

**每个命令的作用：**
- `cd D:\` = 进入 D 盘根目录
- `cd D:\learning_file\python` = 进入你的 Python 项目文件夹
- `cd ..` = 回到上一级（`..` 表示上一级）
- `cd \` = 回到当前盘的根目录

#### 查看当前在哪里

```cmd
cd
```

**这行命令做什么？**
- 不跟任何参数，显示当前所在的目录
- 就像问"我现在在哪里？"

---

### 2. `dir` - 查看文件夹内容（列出文件）

#### 基本用法
```cmd
dir
```

#### 详细解释

**`dir` 是什么意思？**
- `dir` = Directory（目录）
- 作用：列出当前文件夹里的所有文件和子文件夹

**为什么需要查看？**
- 就像在文件管理器里看文件夹里有什么
- 确认文件是否存在
- 查看文件名

#### 实际例子

```cmd
# 查看当前文件夹内容
dir

# 查看指定文件夹内容
dir D:\learning_file\python

# 只显示文件名（简洁模式）
dir /b

# 显示详细信息
dir /w
```

**参数解释：**
- `/b` = bare（简洁），只显示文件名
- `/w` = wide（宽），多列显示

---

### 3. `cls` - 清屏（清除屏幕）

#### 基本用法
```cmd
cls
```

#### 详细解释

**`cls` 是什么意思？**
- `cls` = Clear Screen（清除屏幕）
- 作用：清除屏幕上显示的所有内容

**什么时候用？**
- 屏幕太乱，想清空重新开始
- 就像擦黑板一样

---

### 4. `echo` - 显示文字（打印信息）

#### 基本用法
```cmd
echo 文字内容
```

#### 详细解释

**`echo` 是什么意思？**
- `echo` = 回声（重复你说的话）
- 作用：在屏幕上显示文字

**实际例子：**

```cmd
echo Hello World
echo 你好
```

**输出：**
```
Hello World
你好
```

---

### 5. `python` 或 `py` - 运行 Python

#### 基本用法
```cmd
python --version
py --version
```

#### 详细解释

**`python` 和 `py` 的区别：**
- `python` = 直接调用 Python（如果有多个版本，用默认的）
- `py` = Python 启动器（可以指定版本）

**为什么有两个？**
- Windows 可以安装多个 Python 版本
- `py` 启动器可以帮你选择用哪个版本

#### 实际例子

```cmd
# 查看默认 Python 版本
python --version

# 查看 Python 3.11 版本
py -3.11 --version

# 查看 Python 3.14 版本
py -3.14 --version

# 列出所有已安装的 Python 版本
py -0
```

**参数解释：**
- `--version` = 显示版本号
- `-3.11` = 指定使用 Python 3.11
- `-0` = 列出所有已安装的版本

---

### 6. `pip` - Python 包管理器

#### 基本用法
```cmd
pip install 包名
pip uninstall 包名
pip list
```

#### 详细解释

**`pip` 是什么？**
- `pip` = Pip Installs Packages（pip 安装包）
- 作用：安装、卸载、管理 Python 的第三方库（包）

**为什么需要 pip？**
- Python 自带的功能有限
- 需要安装额外的库（如 pygame）才能做更多事情
- pip 就像手机的应用商店

#### 实际例子

```cmd
# 安装 pygame
pip install pygame

# 卸载 pygame
pip uninstall pygame

# 查看已安装的包
pip list

# 查看某个包的详细信息
pip show pygame
```

---

### 7. `winget` - Windows 包管理器

#### 基本用法
```cmd
winget search 软件名
winget install 软件名
winget uninstall 软件名
```

#### 详细解释

**`winget` 是什么？**
- Windows 自带的软件包管理器
- 可以直接用命令行安装、卸载软件
- 就像手机的应用商店

**为什么需要 winget？**
- 不用手动下载安装程序
- 自动处理环境变量
- 可以批量管理软件

#### 实际例子

```cmd
# 搜索 Python 3.11
winget search Python.Python.3.11

# 安装 Python 3.11
winget install Python.Python.3.11

# 卸载 Python 3.14
winget uninstall Python.Python.3.14

# 列出已安装的软件
winget list
```

---

## 🔧 安装 Python 3.11 的完整步骤（用 CMD）

### 步骤 1：打开 CMD

**方法一：**
1. 按 `Win + R`（Win 键就是键盘上的 Windows 标志键）
2. 输入 `cmd`
3. 按回车

**方法二：**
1. 按 `Win + X`
2. 选择"Windows PowerShell"或"命令提示符"

**方法三：**
1. 在开始菜单搜索"cmd"
2. 点击"命令提示符"

### 步骤 2：检查当前 Python 版本

```cmd
python --version
py -0
```

**这些命令做什么？**
- `python --version` = 查看默认 Python 版本
- `py -0` = 列出所有已安装的 Python 版本

**为什么要先检查？**
- 确认当前有哪些 Python 版本
- 看看是否需要安装 Python 3.11

### 步骤 3：搜索 Python 3.11

```cmd
winget search Python.Python.3.11
```

**这行命令做什么？**
- 在 winget 的软件仓库里搜索 Python 3.11
- 会显示可用的版本和包名

**为什么要搜索？**
- 确认有 Python 3.11 可用
- 获取正确的包名（用于安装）

**输出示例：**
```
名称               ID                          版本
------------------------------------------------------------
Python 3.11.9      Python.Python.3.11         3.11.9150.0
```

### 步骤 4：安装 Python 3.11

```cmd
winget install Python.Python.3.11
```

**这行命令做什么？**
- 自动下载 Python 3.11 安装程序
- 运行安装程序
- 自动配置环境变量（添加到 PATH）

**安装过程会显示什么？**
- 下载进度
- 安装进度
- 完成提示

**需要多长时间？**
- 下载：1-5分钟（取决于网速）
- 安装：1-2分钟

**安装完成后会怎样？**
- Python 3.11 已经可以使用
- 自动添加到系统 PATH
- 可以用 `py -3.11` 来使用

### 步骤 5：验证安装成功

```cmd
py -3.11 --version
py -0
```

**这些命令做什么？**
- `py -3.11 --version` = 查看 Python 3.11 的版本号
- `py -0` = 列出所有 Python 版本（应该能看到 3.11 了）

**如果成功，会显示：**
```
Python 3.11.9
```

**如果失败怎么办？**
- 关闭 CMD 窗口，重新打开（环境变量需要新窗口才能生效）
- 如果还是不行，可能需要重启电脑（很少见）

---

## 🗑️ 卸载 Python 3.14 的完整步骤（用 CMD）

### 步骤 1：查找 Python 3.14 的包名

```cmd
winget list Python
```

**这行命令做什么？**
- 列出所有已安装的 Python 相关软件
- 找到 Python 3.14 的完整包名

**输出示例：**
```
名称               ID                          版本
------------------------------------------------------------
Python 3.14.0      Python.Python.3.14         3.14.0
Python 3.11.9      Python.Python.3.11         3.11.9150.0
```

**为什么要先查找？**
- 确认 Python 3.14 的完整 ID
- 不同安装方式可能有不同的包名

### 步骤 2：卸载 Python 3.14

```cmd
winget uninstall Python.Python.3.14
```

**这行命令做什么？**
- 卸载 Python 3.14
- 会提示确认（输入 Y 确认）

**如果提示找不到，可以尝试：**

```cmd
# 方法一：使用显示的名称
winget uninstall "Python 3.14.0"

# 方法二：使用完整 ID（从 list 命令获取）
winget uninstall Python.Python.3.14
```

**卸载过程会做什么？**
1. 删除 Python 3.14 的安装文件
2. 从系统 PATH 中移除
3. 删除注册表项（Windows 的系统配置）

**需要多长时间？**
- 通常 1-2 分钟

### 步骤 3：验证卸载成功

```cmd
py -0
py -3.14 --version
```

**这些命令做什么？**
- `py -0` = 列出所有 Python 版本（应该看不到 3.14 了）
- `py -3.14 --version` = 尝试使用 Python 3.14（应该会报错"找不到"）

**如果成功，`py -3.14 --version` 会显示：**
```
Python was not found; run without arguments to install from the Microsoft Store, or disable this shortcut from Settings > Manage App Execution Aliases.
```

**这说明 Python 3.14 已经被卸载了。**

---

## 📝 完整操作流程（复制粘贴版）

### 安装 Python 3.11

```cmd
REM 检查当前 Python 版本
python --version
py -0

REM 搜索 Python 3.11
winget search Python.Python.3.11

REM 安装 Python 3.11
winget install Python.Python.3.11

REM 验证安装
py -3.11 --version
py -0
```

### 卸载 Python 3.14

```cmd
REM 查找 Python 3.14
winget list Python

REM 卸载 Python 3.14
winget uninstall Python.Python.3.14

REM 验证卸载
py -0
py -3.14 --version
```

**`REM` 是什么？**
- `REM` = Remark（备注）
- 作用：在批处理文件中添加注释
- 在命令行里可以不用，直接执行命令就行

---

## ⚠️ 注意事项

### 1. 卸载前备份重要项目

**为什么？**
- 虽然卸载不会删除你的代码文件
- 但如果你有虚拟环境，可能需要重新创建

**怎么做？**
- 你的代码在 `D:\learning_file\python`，不会被删除
- 只是 Python 3.14 本身被卸载

### 2. 环境变量更新需要新窗口

**为什么？**
- 环境变量在 CMD 启动时加载
- 安装/卸载后，当前窗口的环境变量不会更新

**怎么办？**
- 关闭当前 CMD 窗口
- 重新打开一个新的 CMD 窗口
- 或者重启电脑（很少需要）

### 3. 多个 Python 版本可以共存

**重要：**
- Windows 可以同时安装多个 Python 版本
- 它们互不干扰
- 使用 `py -3.11` 就是用 3.11
- 使用 `py -3.14` 就是用 3.14

**所以：**
- 如果你不确定，可以先不卸载 Python 3.14
- 先安装 Python 3.11，测试能用后再卸载 3.14

---

## 🎓 学习建议

1. **先理解每个命令的作用**
   - 不要只是复制粘贴
   - 理解为什么这样做

2. **多练习**
   - 尝试不同的命令
   - 看看会发生什么

3. **遇到错误不要慌**
   - 错误信息会告诉你问题在哪里
   - 可以搜索错误信息找解决方案

4. **保存常用命令**
   - 可以创建一个文本文件记录常用命令
   - 需要时直接复制粘贴





