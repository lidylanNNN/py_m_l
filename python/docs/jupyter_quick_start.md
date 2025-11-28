# Jupyter Notebook 快速入门指南

## 🚀 5分钟快速开始

### 1. 启动 Jupyter

```bash
# 激活虚拟环境
conda activate jupyter_env

# 启动 Jupyter Notebook
jupyter notebook
```

### 2. 创建第一个 Notebook

1. 在浏览器中点击 "New" → "Python 3"
2. 在第一个单元格输入：
   ```python
   print("Hello, Jupyter!")
   ```
3. 按 `Shift + Enter` 运行

### 3. 常用快捷键

| 快捷键 | 功能 |
|--------|------|
| `Shift + Enter` | 运行当前单元格并跳到下一个 |
| `Ctrl + Enter` | 运行当前单元格（不跳转） |
| `A` | 在上方插入单元格 |
| `B` | 在下方插入单元格 |
| `D, D` | 删除单元格（按两次D） |
| `M` | 转换为 Markdown 单元格 |
| `Y` | 转换为代码单元格 |
| `Ctrl + S` | 保存 |

---

## 📝 单元格类型

### 代码单元格（Code）
```python
# 写 Python 代码
import numpy as np
x = np.array([1, 2, 3])
print(x)
```

### Markdown 单元格
```markdown
# 这是标题

## 这是二级标题

- 列表项1
- 列表项2

**粗体** *斜体*
```

---

## 💡 实用技巧

### 1. 查看变量值
```python
# 在单元格最后一行，直接写变量名会显示值
x = 10
x  # 显示 10
```

### 2. 使用魔法命令
```python
# 查看运行时间
%time sum(range(100))

# 查看变量
%whos

# 运行外部 Python 文件
%run script.py

# 显示图片
%matplotlib inline
```

### 3. 多行输出
```python
from IPython.core.interactiveshell import InteractiveShell
InteractiveShell.ast_node_interactivity = "all"
```

---

## 🔧 安装包

在 Notebook 中安装包：
```python
# 方法1：使用 pip
!pip install 包名

# 方法2：使用 conda
!conda install 包名
```

---

## 📊 数据可视化示例

```python
import matplotlib.pyplot as plt
import numpy as np

# 生成数据
x = np.linspace(0, 10, 100)
y = np.sin(x)

# 绘图
plt.figure(figsize=(10, 6))
plt.plot(x, y)
plt.title('正弦波')
plt.xlabel('X')
plt.ylabel('Y')
plt.grid(True)
plt.show()
```

---

## 🎯 最佳实践

1. **定期保存**：`Ctrl + S`
2. **使用 Markdown 写说明**：让 Notebook 更易读
3. **清理输出**：避免文件过大
4. **版本控制**：使用 Git 管理重要 Notebook
5. **导出为其他格式**：
   - File → Download as → PDF
   - File → Download as → HTML

---

## ❓ 常见问题

**Q: 如何重启内核？**
A: Kernel → Restart

**Q: 如何清除所有输出？**
A: Cell → All Output → Clear

**Q: 如何导出为 Python 脚本？**
A: File → Download as → Python (.py)

---

**开始你的 Jupyter 之旅吧！** 🎉



