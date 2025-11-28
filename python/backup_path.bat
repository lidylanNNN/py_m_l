@echo off
REM PATH 备份工具
REM 使用方法：双击运行此文件，会自动备份当前 PATH

echo ========================================
echo PATH 备份工具
echo ========================================
echo.

REM 创建备份文件名（带日期时间）
set "backup_file=path_backup_%date:~0,4%%date:~5,2%%date:~8,2%_%time:~0,2%%time:~3,2%%time:~6,2%.txt"
set "backup_file=%backup_file: =0%"

REM 备份 PATH
echo %PATH% > "%backup_file%"

echo [成功] PATH 已备份到: %backup_file%
echo.
echo 备份内容预览：
echo ----------------------------------------
type "%backup_file%"
echo ----------------------------------------
echo.
echo 提示：请妥善保管此备份文件，以便需要时恢复 PATH
echo.
pause



