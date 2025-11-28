# 解决 python 命令被 WindowsApps 拦截的问题

## 🚨 问题诊断

### 为什么 `python --version` 不工作？

**根本原因：**
- PATH 中有 `C:\Users\HT\AppData\Local\Microsoft\WindowsApps`
- 这个路径在 Python 3.11 路径**之前**
- Windows 10/11 在这个目录里放了一个 `python.exe` 的**占位符**
- 当你输入 `python` 时，系统先找到这个占位符
- 占位符会提示你去 Microsoft Store 安装 Python
- **真正的 Python 3.11 被拦截了！**

**简单比喻：**
- 就像你问路，第一个遇到的人说"去商店买"，但真正的路在后面
- 系统找到了第一个"假"的 python.exe，就不继续找了

---

## ✅ 解决方案

### 方法一：调整 PATH 顺序（推荐）

**原理：**
- 把 Python 3.11 的路径移到 WindowsApps **之前**
- 这样系统会先找到真正的 Python 3.11

**步骤：**

1. **按 `Win + R`，输入 `sysdm.cpl`，回车**

2. **点击"环境变量"**

3. **编辑"系统变量"中的 `Path`**

4. **找到以下路径：**
   - `C:\Users\HT\AppData\Local\Programs\Python\Python311`
   - `C:\Users\HT\AppData\Local\Programs\Python\Python311\Scripts`

5. **选中这两个路径，点击"上移"按钮**
   - 一直移到 `C:\Users\HT\AppData\Local\Microsoft\WindowsApps` **之前**

6. **点击"确定"保存**

7. **重要：关闭所有 CMD 窗口，重新打开一个新的 CMD 窗口！**

8. **验证：**
   ```cmd
   python --version
   where python
   ```

**预期输出：**
```
Python 3.11.9
C:\Users\HT\AppData\Local\Programs\Python\Python311\python.exe
```

---

### 方法二：禁用 WindowsApps 的 Python 占位符

**原理：**
- 直接禁用 WindowsApps 中的 python.exe 占位符
- 这样系统就不会找到它了

**步骤：**

1. **按 `Win + I` 打开设置**

2. **搜索"应用执行别名"或 "App Execution Aliases"**

3. **找到 "python.exe" 和 "python3.exe"**

4. **关闭这两个开关**

5. **关闭所有 CMD 窗口，重新打开**

6. **验证：**
   ```cmd
   python --version
   ```

**优点：**
- 彻底解决问题
- 不影响其他程序

**缺点：**
- 需要修改系统设置

---

### 方法三：使用 py 启动器（临时解决方案）

**如果暂时不想修改 PATH：**

**直接使用：**
```cmd
py -3.11 --version
py -3.11 main.py
```

**或者设置别名：**
```cmd
doskey python=py -3.11 $*
```

**这行命令做什么？**
- `doskey` = 创建命令别名
- `python` = 新命令名
- `py -3.11 $*` = 实际执行的命令（`$*` 表示所有参数）

**缺点：**
- 只在当前 CMD 窗口有效
- 关闭窗口后失效

---

## 🔍 验证问题

### 检查 python 命令指向哪里

**在 CMD 中执行：**
```cmd
where python
```

**如果显示：**
```
C:\Users\HT\AppData\Local\Microsoft\WindowsApps\python.exe
```

**说明：**
- ❌ 找到的是占位符，不是真正的 Python
- 需要调整 PATH 顺序或禁用占位符

**如果显示：**
```
C:\Users\HT\AppData\Local\Programs\Python\Python311\python.exe
```

**说明：**
- ✅ 找到的是真正的 Python 3.11
- 但可能还是不能运行（需要检查其他问题）

---

### 检查 Python 3.11 是否存在

**在 CMD 中执行：**
```cmd
dir "C:\Users\HT\AppData\Local\Programs\Python\Python311\python.exe"
```

**如果显示文件信息：**
- ✅ Python 3.11 已正确安装

**如果显示"找不到文件"：**
- ❌ Python 3.11 可能没有正确安装
- 需要重新安装

---

## 📝 完整解决步骤（推荐方法一）

### 步骤 1：打开环境变量设置

1. 按 `Win + R`
2. 输入 `sysdm.cpl`
3. 按回车
4. 点击"环境变量"

### 步骤 2：调整 PATH 顺序

1. 编辑"系统变量"中的 `Path`
2. 找到这两个路径：
   - `C:\Users\HT\AppData\Local\Programs\Python\Python311`
   - `C:\Users\HT\AppData\Local\Programs\Python\Python311\Scripts`
3. 选中它们，点击"上移"
4. 移到 `C:\Users\HT\AppData\Local\Microsoft\WindowsApps` **之前**
5. 确定保存

### 步骤 3：验证

**关闭所有 CMD，重新打开，然后：**
```cmd
python --version
where python
```

**应该显示：**
```
Python 3.11.9
C:\Users\HT\AppData\Local\Programs\Python\Python311\python.exe
```

---

## ⚠️ 注意事项

### 为什么 WindowsApps 会在 PATH 中？

**原因：**
- Windows 10/11 默认把 WindowsApps 放在 PATH 中
- 这是为了支持 Microsoft Store 的应用
- 但它的 python.exe 只是一个占位符

### 调整顺序 vs 删除 WindowsApps

**调整顺序（推荐）：**
- ✅ 保留 WindowsApps（其他程序可能需要）
- ✅ 只是让 Python 3.11 优先
- ✅ 更安全

**删除 WindowsApps：**
- ⚠️ 可能影响其他程序
- ⚠️ 不推荐

---

## ✅ 验证清单

完成操作后，请确认：

- [ ] `python --version` 显示 `Python 3.11.9`
- [ ] `where python` 指向 `C:\Users\HT\AppData\Local\Programs\Python\Python311\python.exe`
- [ ] `pip --version` 显示 pip 版本
- [ ] `python main.py` 可以运行游戏

如果所有项目都打勾，说明问题解决了！🎉



