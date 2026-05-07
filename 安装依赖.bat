@echo off
chcp 65001 >nul
echo ========================================
echo 正在安装 Python 依赖包...
echo ========================================
echo.
pip install -r requirements.txt
echo.
echo ========================================
echo 依赖安装完成！
echo ========================================
pause
