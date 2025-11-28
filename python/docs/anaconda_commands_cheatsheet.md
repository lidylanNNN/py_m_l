# Anaconda 命令速查表

## 🔧 环境管理

### 创建环境
```bash
# 创建基础环境
conda create -n 环境名 python=3.11

# 创建并安装包
conda create -n 环境名 python=3.11 numpy pandas

# 从配置文件创建
conda env create -f environment.yml
```

### 激活/退出环境
```bash
# 激活环境
conda activate 环境名

# 退出环境
conda deactivate
```

### 查看环境
```bash
# 列出所有环境
conda env list
conda info --envs

# 查看当前环境信息
conda info
```

### 删除环境
```bash
# 删除环境
conda env remove -n 环境名
conda remove -n 环境名 --all
```

### 导出/导入环境
```bash
# 导出环境配置
conda env export > environment.yml

# 导出为 requirements.txt（pip格式）
pip freeze > requirements.txt

# 从配置文件创建环境
conda env create -f environment.yml
```

---

## 📦 包管理

### 安装包
```bash
# 使用 conda 安装（推荐）
conda install 包名
conda install numpy pandas matplotlib

# 使用 pip 安装
pip install 包名

# 安装特定版本
conda install 包名=版本号
pip install 包名==版本号

# 从 conda-forge 安装
conda install -c conda-forge 包名
```

### 查看包
```bash
# 列出已安装的包
conda list
pip list

# 查看特定包信息
conda search 包名
pip show 包名
```

### 更新包
```bash
# 更新单个包
conda update 包名
pip install --upgrade 包名

# 更新所有包
conda update --all
pip list --outdated
```

### 卸载包
```bash
# 卸载包
conda remove 包名
pip uninstall 包名

# 卸载多个包
conda remove 包1 包2 包3
```

---

## 🚀 Jupyter 相关

### 启动 Jupyter
```bash
# 启动 Jupyter Notebook
jupyter notebook

# 启动 JupyterLab
jupyter lab

# 指定端口启动
jupyter notebook --port 8889
```

### Jupyter 配置
```bash
# 生成配置文件
jupyter notebook --generate-config

# 设置密码
jupyter notebook password

# 查看配置目录
jupyter --config-dir
```

### 安装 Jupyter 扩展
```bash
# 安装 JupyterLab 扩展
jupyter labextension install 扩展名

# 列出已安装扩展
jupyter labextension list
```

---

## 🔍 搜索和查找

```bash
# 搜索包
conda search 包名

# 查找包的所有版本
conda search 包名 --info

# 查看包依赖
conda info 包名
```

---

## 🧹 清理和维护

```bash
# 清理未使用的包
conda clean --all

# 清理包缓存
conda clean --packages

# 更新 conda
conda update conda

# 更新 Anaconda
conda update anaconda
```

---

## 📊 常用数据科学包安装

```bash
# 基础数据科学栈
conda install numpy pandas matplotlib seaborn

# 机器学习
conda install scikit-learn scipy

# 深度学习（可选）
conda install pytorch tensorflow -c pytorch

# 数据处理
conda install jupyter jupyterlab

# 完整数据科学环境
conda install numpy pandas matplotlib seaborn scikit-learn jupyter jupyterlab
```

---

## 🎯 实用技巧

### 1. 在 Jupyter 中安装包
```python
# 在 Notebook 单元格中运行
!pip install 包名
!conda install 包名
```

### 2. 查看环境路径
```bash
# 查看当前环境的 Python 路径
python -c "import sys; print(sys.executable)"

# 查看 conda 安装路径
conda info --base
```

### 3. 克隆环境
```bash
# 克隆现有环境
conda create -n 新环境名 --clone 原环境名
```

### 4. 导出环境到 requirements.txt
```bash
# 激活环境后
pip freeze > requirements.txt
```

---

## ⚠️ 常见问题

### 问题：conda 命令找不到
**解决：** 重新安装 Anaconda 并勾选 "Add to PATH"

### 问题：包安装失败
**解决：** 
```bash
# 尝试使用 conda-forge
conda install -c conda-forge 包名

# 或使用 pip
pip install 包名
```

### 问题：环境激活失败
**解决：**
```bash
# 初始化 conda（在 PowerShell 中）
conda init powershell

# 或使用 Anaconda Prompt
```

---

## 📚 更多资源

- [Conda 官方文档](https://docs.conda.io/)
- [Anaconda 文档](https://docs.anaconda.com/)
- [Jupyter 文档](https://jupyter.org/documentation)

---

**提示：** 保存此速查表，随时查阅！ 📝



