@echo off
chcp 65001 >nul
echo ========================================
echo Anaconda Jupyter 环境快速设置脚本
echo ========================================
echo.

REM 检查 conda 是否安装
where conda >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未找到 conda 命令！
    echo 请先安装 Anaconda，并确保添加到 PATH 环境变量。
    echo.
    echo 安装步骤：
    echo 1. 下载 Anaconda: https://www.anaconda.com/products/distribution
    echo 2. 安装时勾选 "Add Anaconda to PATH"
    echo 3. 重新运行此脚本
    pause
    exit /b 1
)

echo [1/5] 检查 conda 版本...
conda --version
echo.

echo [2/5] 创建虚拟环境 jupyter_env...
conda create -n jupyter_env python=3.11 -y
if %errorlevel% neq 0 (
    echo [警告] 环境可能已存在，继续下一步...
)
echo.

echo [3/5] 激活环境并安装 Jupyter...
call conda activate jupyter_env
if %errorlevel% neq 0 (
    echo [错误] 无法激活环境
    pause
    exit /b 1
)

echo [4/5] 安装 Jupyter 和数据科学包...
conda install jupyter numpy pandas matplotlib seaborn scikit-learn -y
if %errorlevel% neq 0 (
    echo [警告] 某些包安装可能失败，尝试使用 pip...
    pip install jupyter numpy pandas matplotlib seaborn scikit-learn
)
echo.

echo [5/5] 验证安装...
jupyter --version
python --version
echo.

echo ========================================
echo 安装完成！
echo ========================================
echo.
echo 使用方法：
echo 1. 激活环境: conda activate jupyter_env
echo 2. 启动 Jupyter: jupyter notebook
echo.
echo 详细教程请查看: docs\anaconda_jupyter_setup.md
echo.
pause



