# Guess Words - 猜单词游戏

一个基于 Flask 的英语单词猜测游戏，支持用户注册登录、多种难度等级、自定义单词表和排行榜。

## 功能特性

- 用户注册与登录
- 三种单词等级（按单词长度自动分级）
- 随机打乱字母，玩家猜出正确单词
- 支持上传自定义单词表（txt 格式）
- 排行榜系统

## 快速开始

### 环境要求

- Python 3.6+
- Flask

### 安装依赖

```bash
pip install flask
```

### 初始化数据库

项目需要两个 SQLite 数据库文件。运行以下命令初始化：

```bash
python -c "
import sqlite3
# 初始化用户数据库
conn = sqlite3.connect('db_user.sqlite')
conn.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT, username TEXT, password TEXT, score INTEGER DEFAULT 0)')
conn.commit()
conn.close()
# 初始化单词数据库
conn = sqlite3.connect('db_words.sqlite')
conn.execute('CREATE TABLE IF NOT EXISTS level1 (WordID INTEGER PRIMARY KEY AUTOINCREMENT, Word TEXT, DifficultyLevel INTEGER, words_CN TEXT)')
conn.execute('CREATE TABLE IF NOT EXISTS level2 (WordID INTEGER PRIMARY KEY AUTOINCREMENT, Word TEXT, DifficultyLevel INTEGER, words_CN TEXT)')
conn.execute('CREATE TABLE IF NOT EXISTS level3 (WordID INTEGER PRIMARY KEY AUTOINCREMENT, Word TEXT, DifficultyLevel INTEGER, words_CN TEXT)')
conn.commit()
conn.close()
"
```

### 导入单词数据

将单词文件放入 `words/` 目录（格式：`英文单词\t中文释义`，每行一个），然后通过网页界面上传。

示例格式：
```
apple	n.苹果
book	n.书
```

### 运行

```bash
python run.py
```

访问 `http://127.0.0.1:5000/` 即可使用。

## 使用说明

1. 先注册账号，再登录
2. 登录后在菜单页选择单词数量和等级，提交后点击开始
3. 根据打乱的字母猜出正确单词
4. 排行榜每 5 秒更新一次

## 注意事项

- 本应用为学校小作业项目，未做移动端适配，建议电脑端使用
- 暂不支持密码找回功能

## 项目结构

```
guess-words/
├── run.py              # 应用入口
├── init.py             # Flask 应用初始化
├── routes.py           # 路由与业务逻辑
├── wsgi.py             # WSGI 入口（用于生产环境部署）
├── templates/          # HTML 模板
├── static/             # 静态资源（CSS/JS/字体/图片/音效）
├── words/              # 单词数据和导入脚本
└── DB/                 # 数据库建表 SQL
```
# guess-words-python
