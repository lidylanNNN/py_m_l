# Jupyter 使用完整指南

## 🚀 快速开始

### 第一步：启动 Jupyter

```bash
# 1. 打开 Anaconda Prompt 或命令行

# 2. 激活虚拟环境（如果使用虚拟环境）
conda activate jupyter_env

# 3. 启动 Jupyter Notebook
jupyter notebook

# 或启动 JupyterLab（推荐，更现代）
jupyter lab
```

**启动后：**
- 浏览器会自动打开 `http://localhost:8888`
- 如果没有自动打开，手动在浏览器输入该地址

---

## 📝 基本操作

### 1. 创建新的 Notebook

**方法 1：从主界面创建**
1. 在 Jupyter 主界面，点击右上角 **"New"** 按钮
2. 选择 **"Python 3"**（或你安装的其他内核）

**方法 2：从菜单创建**
1. 点击 **"File"** → **"New Notebook"** → **"Python 3"**

### 2. 保存 Notebook

- **快捷键**：`Ctrl + S`
- **菜单**：File → Save
- 文件会自动保存为 `.ipynb` 格式

### 3. 运行代码

**运行当前单元格：**
- `Shift + Enter`：运行并跳到下一个单元格
- `Ctrl + Enter`：运行但不跳转

**运行所有单元格：**
- Cell → Run All

**停止运行：**
- 点击工具栏的 **"Interrupt"** 按钮（⚫）
- 或按 `I, I`（按两次 I，在命令模式下）

---

## ⌨️ 重要快捷键

### 命令模式（按 `Esc` 进入）

| 快捷键 | 功能 |
|--------|------|
| `Enter` | 进入编辑模式 |
| `A` | 在上方插入单元格 |
| `B` | 在下方插入单元格 |
| `D, D` | 删除单元格（按两次 D） |
| `Z` | 撤销删除 |
| `M` | 转换为 Markdown 单元格 |
| `Y` | 转换为代码单元格 |
| `Shift + Enter` | 运行单元格 |
| `Ctrl + Enter` | 运行单元格（不跳转） |
| `S` | 保存 Notebook |

### 编辑模式（在单元格内）

| 快捷键 | 功能 |
|--------|------|
| `Esc` | 退出编辑模式 |
| `Tab` | 代码补全 |
| `Shift + Tab` | 显示函数帮助 |
| `Ctrl + ]` | 缩进 |
| `Ctrl + [` | 取消缩进 |

---

## 📋 单元格类型

### 1. 代码单元格（Code）

用于写 Python 代码：

```python
# 这是代码单元格
x = 10
y = 20
print(x + y)
```

**转换为代码单元格：**
- 按 `Y`（命令模式下）
- 或点击工具栏的代码图标

### 2. Markdown 单元格

用于写文字说明、标题、列表等：

```markdown
# 一级标题
## 二级标题
### 三级标题

**粗体文字** *斜体文字*

- 列表项1
- 列表项2

1. 有序列表1
2. 有序列表2

`代码片段`
```

**转换为 Markdown：**
- 按 `M`（命令模式下）
- 或点击工具栏的 Markdown 图标

### 3. Raw 单元格

纯文本，不会被执行，通常不使用。

---

## 💡 实用功能

### 1. 查看变量值

在单元格最后一行直接写变量名，会显示值：

```python
x = 10
y = 20
x  # 显示 10
y  # 显示 20
x + y  # 显示 30
```

### 2. 多行输出

默认只显示最后一个表达式的结果，可以设置显示所有：

```python
from IPython.core.interactiveshell import InteractiveShell
InteractiveShell.ast_node_interactivity = "all"

# 现在所有表达式都会显示结果
x = 10
y = 20
x
y
```

### 3. 代码补全

- 输入代码时按 `Tab` 键自动补全
- 输入函数名后按 `Shift + Tab` 查看帮助文档

```python
import pandas as pd
pd.read_  # 按 Tab 会显示所有以 read_ 开头的函数
pd.read_csv  # 按 Shift+Tab 查看帮助
```

### 4. 魔法命令（Magic Commands）

Jupyter 提供了一些特殊命令，以 `%` 开头：

```python
# 查看运行时间
%time sum(range(100))

# 查看所有变量
%whos

# 运行外部 Python 文件
%run script.py

# 显示图片（在 Notebook 中显示，不弹出窗口）
%matplotlib inline

# 显示所有魔法命令
%lsmagic
```

### 5. 在 Notebook 中安装包

```python
# 使用 pip 安装
!pip install 包名

# 使用 conda 安装
!conda install 包名

# 注意：安装后可能需要重启内核
```

---

## 📊 数据可视化示例

### 示例 1：简单绘图

```python
import matplotlib.pyplot as plt
import numpy as np

# 生成数据
x = np.linspace(0, 10, 100)
y = np.sin(x)

# 绘图
plt.figure(figsize=(10, 6))
plt.plot(x, y, label='sin(x)')
plt.title('正弦波')
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.grid(True)
plt.show()
```

### 示例 2：使用 Pandas 处理数据

```python
import pandas as pd

# 创建数据
data = {
    '姓名': ['张三', '李四', '王五'],
    '年龄': [20, 25, 30],
    '分数': [85, 90, 88]
}

df = pd.DataFrame(data)
df  # 显示表格

# 数据分析
print(f"平均年龄: {df['年龄'].mean()}")
print(f"平均分数: {df['分数'].mean()}")
```

---

## 🎯 实际使用示例

### 示例：Python 学习笔记

```markdown
# Python 学习笔记

## 第一章：变量和数据类型

### 1.1 变量定义
```

```python
# 定义变量
name = "张三"
age = 20
height = 175.5

print(f"姓名: {name}")
print(f"年龄: {age}")
print(f"身高: {height}cm")
```

```markdown
### 1.2 数据类型
```

```python
# 查看数据类型
print(type(name))    # <class 'str'>
print(type(age))     # <class 'int'>
print(type(height))   # <class 'float'>
```

### 示例：数据分析流程

```markdown
# 数据分析项目

## 步骤 1：导入库
```

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
```

```markdown
## 步骤 2：读取数据
```

```python
# 读取 CSV 文件
df = pd.read_csv('data.csv')
df.head()  # 查看前5行
```

```markdown
## 步骤 3：数据清洗
```

```python
# 检查缺失值
df.isnull().sum()

# 删除缺失值
df = df.dropna()
```

```markdown
## 步骤 4：数据分析
```

```python
# 统计信息
df.describe()

# 分组统计
df.groupby('category').mean()
```

```markdown
## 步骤 5：可视化
```

```python
# 绘制图表
plt.figure(figsize=(10, 6))
plt.plot(df['x'], df['y'])
plt.show()
```

---

## 🔧 高级功能

### 1. 内核管理

**重启内核：**
- Kernel → Restart
- 或点击工具栏的重启按钮

**重启并清除输出：**
- Kernel → Restart & Clear Output

**中断运行：**
- Kernel → Interrupt

### 2. 导出 Notebook

**导出为其他格式：**
- File → Download as → PDF
- File → Download as → HTML
- File → Download as → Python (.py)

### 3. 清理输出

**清除所有输出：**
- Cell → All Output → Clear

**清除单个单元格输出：**
- 选中单元格 → Cell → Current Outputs → Clear

### 4. 查找和替换

- `Ctrl + F`：查找
- `Ctrl + H`：查找和替换

### 5. 单元格合并和拆分

**合并单元格：**
- 选中多个单元格 → Edit → Merge Cells

**拆分单元格：**
- 在要拆分的位置按 `Ctrl + Shift + -`

---

## 📁 文件管理

### 上传文件

1. 在 Jupyter 主界面点击 **"Upload"** 按钮
2. 选择要上传的文件
3. 点击 **"Upload"** 确认

### 创建文件夹

1. 在 Jupyter 主界面点击 **"New"** → **"Folder"**
2. 文件夹会命名为 "Untitled Folder"
3. 可以重命名：选中文件夹 → 点击 "Rename"

### 删除文件

1. 选中文件
2. 点击 **"Delete"** 按钮
3. 确认删除

---

## ⚠️ 常见问题

### 问题 1：代码运行没反应

**解决方法：**
1. 检查是否选择了正确的内核
2. 重启内核：Kernel → Restart
3. 检查代码是否有语法错误

### 问题 2：图表不显示

**解决方法：**
```python
# 添加这行代码
%matplotlib inline
import matplotlib.pyplot as plt
```

### 问题 3：导入的包找不到

**解决方法：**
```python
# 在 Notebook 中安装
!pip install 包名

# 安装后重启内核
```

### 问题 4：Notebook 文件太大

**解决方法：**
1. 清除输出：Cell → All Output → Clear
2. 删除不需要的单元格
3. 保存文件

### 问题 5：无法启动 Jupyter

**解决方法：**
```bash
# 检查是否安装
jupyter --version

# 重新安装
pip install --upgrade jupyter

# 检查端口是否被占用
jupyter notebook --port 8889
```

---

## 🎓 学习建议

### 1. 组织 Notebook 结构

```markdown
# 项目标题

## 1. 导入库
[代码单元格]

## 2. 数据加载
[代码单元格]

## 3. 数据分析
[代码单元格]

## 4. 结果可视化
[代码单元格]

## 5. 总结
[Markdown 单元格]
```

### 2. 写清晰的注释

```python
# 不好的写法
x = 10
y = 20
z = x + y

# 好的写法
# 计算两个数的和
first_number = 10
second_number = 20
result = first_number + second_number
print(f"结果: {result}")
```

### 3. 使用 Markdown 写说明

在每个代码块前用 Markdown 说明：
- 这段代码做什么
- 为什么这样做
- 预期结果是什么

### 4. 定期保存

- 养成按 `Ctrl + S` 的习惯
- Jupyter 会自动保存，但手动保存更保险

---

## 🔗 相关资源

- [Jupyter 官方文档](https://jupyter.org/documentation)
- [Jupyter Notebook 教程](https://jupyter-notebook.readthedocs.io/)
- [JupyterLab 文档](https://jupyterlab.readthedocs.io/)

---

## 📝 快速参考卡片

```
启动 Jupyter:     jupyter notebook 或 jupyter lab
运行代码:        Shift + Enter
保存:            Ctrl + S
插入单元格:      A (上方) / B (下方)
删除单元格:      D, D
转换为 Markdown: M
转换为代码:      Y
重启内核:        Kernel → Restart
```

---

**现在你已经掌握了 Jupyter 的基本使用方法！开始创建你的第一个 Notebook 吧！** 🎉



