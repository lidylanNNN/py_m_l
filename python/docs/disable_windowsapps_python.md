# 禁用 WindowsApps 的 Python 占位符（彻底解决）

## 🎯 问题确认

从你的输出可以看到：
```
C:\Users\HT\AppData\Local\Microsoft\WindowsApps\python.exe  ← 占位符（第一位）
C:\Users\HT\AppData\Local\Programs\Python\Python311\python.exe  ← 真正的 Python（第二位）
```

**问题：** 即使调整了 PATH 顺序，WindowsApps 的占位符仍然优先。

**原因：** Windows 10/11 的应用执行别名（App Execution Aliases）优先级很高，会拦截命令。

---

## ✅ 解决方案：禁用应用执行别名

### 方法一：通过设置界面（推荐，最简单）

#### 步骤 1：打开设置

**方法 A：**
1. 按 `Win + I`（Win 键就是键盘上的 Windows 标志键）
2. 打开 Windows 设置

**方法 B：**
1. 点击开始菜单
2. 点击"设置"（齿轮图标）

---

#### 步骤 2：搜索应用执行别名

1. 在设置窗口的搜索框中输入：**应用执行别名**
   - 或者输入：**App Execution Aliases**
2. 点击搜索结果

**或者手动导航：**
1. 点击"应用"
2. 点击"应用和功能"
3. 在右侧找到"应用执行别名"（可能需要滚动）

---

#### 步骤 3：禁用 Python 占位符

**在"应用执行别名"页面中，找到以下两个开关：**

1. **python.exe** - 关闭这个开关
2. **python3.exe** - 关闭这个开关（如果有的话）

**操作：**
- 点击开关，让它变成"关闭"状态
- 两个都要关闭

---

#### 步骤 4：验证

**重要：关闭所有 CMD 窗口，重新打开一个新的 CMD 窗口！**

**在新 CMD 窗口中执行：**
```cmd
where python
python --version
```

**预期输出：**
```
C:\Users\HT\AppData\Local\Programs\Python\Python311\python.exe
Python 3.11.9
```

**如果成功：**
- ✅ `where python` 只显示一个路径（Python 3.11）
- ✅ `python --version` 显示版本号

---

### 方法二：通过注册表（高级方法）

**⚠️ 警告：修改注册表有风险，如果不确定，使用方法一！**

#### 步骤 1：打开注册表编辑器

1. 按 `Win + R`
2. 输入 `regedit`
3. 按回车
4. 如果提示管理员权限，点击"是"

---

#### 步骤 2：导航到注册表位置

**在注册表编辑器中，导航到：**

```
HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\App Paths
```

**或者：**

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths
```

---

#### 步骤 3：删除 Python 相关项

**找到以下项（如果存在）：**
- `python.exe`
- `python3.exe`

**删除它们：**
1. 右键点击项
2. 选择"删除"
3. 确认删除

**⚠️ 注意：** 只删除 WindowsApps 相关的，不要删除其他 Python 项！

---

#### 步骤 4：验证

**关闭所有 CMD，重新打开，然后：**
```cmd
where python
python --version
```

---

## 🔍 如果设置界面找不到"应用执行别名"

### 替代方法：直接访问

**在 CMD 中执行：**
```cmd
start ms-settings:appsfeatures-app
```

**这行命令做什么？**
- 直接打开"应用和功能"设置页面
- 然后找到"应用执行别名"

**或者：**
```cmd
start ms-settings:appsfeatures
```

---

## 📝 完整操作步骤（推荐方法一）

### 步骤 1：打开设置
- 按 `Win + I`

### 步骤 2：搜索"应用执行别名"
- 在搜索框输入：**应用执行别名**

### 步骤 3：禁用 Python 占位符
- 关闭 `python.exe` 开关
- 关闭 `python3.exe` 开关（如果有）

### 步骤 4：验证
- **关闭所有 CMD 窗口，重新打开**
- 执行：`python --version`
- 应该显示：`Python 3.11.9`

---

## ✅ 验证清单

完成操作后，请确认：

- [ ] `where python` 只显示一个路径（Python 3.11）
- [ ] `python --version` 显示 `Python 3.11.9`
- [ ] `pip --version` 显示 pip 版本
- [ ] `python main.py` 可以运行游戏

如果所有项目都打勾，说明问题解决了！🎉

---

## ❓ 常见问题

### Q1: 找不到"应用执行别名"选项？

**解决方法：**
- 确保 Windows 10 版本是 1809 或更高
- 或者使用命令行直接打开：`start ms-settings:appsfeatures-app`

### Q2: 禁用后其他程序受影响吗？

**不会！**
- 只禁用 WindowsApps 的占位符
- 不影响真正的 Python 安装
- 不影响其他程序

### Q3: 禁用后还能恢复吗？

**可以！**
- 随时可以重新打开开关
- 不会造成任何损害

### Q4: 为什么调整 PATH 顺序不行？

**原因：**
- Windows 的应用执行别名优先级很高
- 即使 PATH 顺序正确，占位符仍然会拦截
- 必须禁用占位符才能彻底解决

---

## 🎯 总结

**最简单有效的方法：**
1. `Win + I` 打开设置
2. 搜索"应用执行别名"
3. 关闭 `python.exe` 和 `python3.exe` 开关
4. 关闭 CMD，重新打开
5. 验证：`python --version`

**这样就能彻底解决问题！**



