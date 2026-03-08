@echo off
chcp 65001 >nul
echo =======================================================
echo 校园失物招领系统 - 启动脚本
echo =======================================================
echo.
echo 正在检查 Java 环境...
java -version >nul 2>&1
if %errorlevel% neq 0 (
    echo 【错误】未检测到 Java 环境，请先安装 JDK 17 并配置环境变量。
    pause
    exit
)
echo Java 环境检测通过！
echo.
echo 正在加载系统... (请确保已在 MySQL 中运行 database.sql 并且服务端口 8080 未被占用)
echo.

java -jar app.jar
pause
