import os
import random
import sqlite3

from flask import Blueprint, render_template, request, jsonify

from words.read_word_to_sql import read_words_to_sql

bp = Blueprint('main', __name__)


# 连接数据库
def get_db_connection(a):
    conn = sqlite3.connect(a)
    conn.row_factory = sqlite3.Row
    return conn


# 处理登录和注册请求
@bp.route('/')
def index():
    return render_template('index.html')


@bp.route('/index', methods=['POST'])
def auth():
    data = request.get_json()
    action = data.get('action')

    if action == 'login':
        return handle_login(data)
    elif action == 'register':
        return handle_register(data)
    else:
        return jsonify({'success': False, 'message': 'Invalid action'})


def handle_login(data):
    # 获取表单数据
    username = data.get('username')
    print(username)
    password = data.get('password')
    print(password)

    # 查询数据库
    conn = get_db_connection('db_user.sqlite')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()

    if user and user['password'] == password:
        return jsonify({'success': True,
                        'username': user['username'],
                        'score': user['score'],
                        })
    else:
        return jsonify({'success': False})


def handle_register(data):
    email = data.get('email')
    print(email)
    username = data.get('username')
    print(username)
    password = data.get('password')
    print(password)

    conn = get_db_connection('db_user.sqlite')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    existing_user = cursor.fetchone()
    print(existing_user)

    if existing_user:
        conn.close()
        return jsonify({'success': False, 'message': 'Username already exists'})

    cursor.execute("INSERT INTO users (email, username, password, score) VALUES (?, ?, ?, ?)",
                   (email, username, password, 0))
    conn.commit()
    conn.close()
    print('register success')
    return jsonify({'success': True, 'message': 'User registered successfully'})


# 处理游戏界面
@bp.route('/menu', methods=['POST', 'GET'])
def menu():
    if request.method == 'POST':
        try:
            number = request.form.get('number')
            number = int(number)
            level = request.form.get('level')
            level = str(level)
            model = request.form.get('model')
            conn = get_db_connection('db_words.sqlite')
            cursor = conn.cursor()
            insert_sql = ''
            if model == '1':
                insert_sql = get_words_from_db_sui(level)
            if model == '2':
                insert_sql = get_words_from_db(level)
            cursor.execute(insert_sql, (number,))
            conn.commit()
            words = cursor.fetchall()
            conn.close()
            words = [dict(word) for word in words]
            print(words)
            return render_template('menu.html', words=words, feedback=f"Showing {number} words")
        except Exception as e:
            print(e)
            return render_template('menu.html', feedback="Invalid input")
    return render_template('menu.html')


def get_words_from_db(level):
    insert_sql = f"SELECT * FROM {level} ORDER BY WordID LiMIT ?"
    return insert_sql


@bp.route('/game')
def game_page():
    return render_template('game.html')


@bp.route('/game', methods=['POST', 'GET'])
def game():
    data = request.get_json()
    action = data.get('action')
    word = ''
    if action == 'get_words':
        word_list = data.get('words')
        jumbled_words_list = [{'DifficultyLevel': word['DifficultyLevel'],
                               'WordID': word['WordID'],
                               'words_CN': word['words_CN'],
                               'jumbled': none_order(word['Word'])}
                              for word in word_list]
        print(jumbled_words_list)
        return jsonify({'success': True, 'jumbled': jumbled_words_list})
    elif action == 'answer':
        return check_answer(data, word)
    elif action == 'score':
        score = data.get('score')
        conn = get_db_connection('db_user.sqlite')
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET score = ? WHERE username = ?", (score, data.get('username')))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    else:
        return jsonify({'success': False, 'message': 'Invalid action'})


def check_answer(data, words_list):
    # 从传入的数据中获取答案
    answer = data.get('answer')

    # 遍历单词列表，检查答案是否在其中
    for word in words_list:
        if word['Word'] == answer:
            return jsonify({'success': True, 'message': 'Correct'})

    # 如果遍历完没有找到答案
    return jsonify({'success': False, 'message': 'Wrong'})


def get_words_from_db_sui(level):
    insert_sql = f"SELECT * FROM {level} ORDER BY RANDOM() LiMIT ?"
    return insert_sql


def none_order(word):
    jumble = ""
    while word:
        position = random.randrange(len(word))
        jumble += word[position]
        word = word[:position] + word[position + 1:]
    return jumble


@bp.route('/addwords', methods=['POST'])
def addadd():
    if request.method == 'POST':
        target_directory = os.path.join('words')
        name = request.form.get('username')
        print(name + 'urowujhgowgrhrw')
        # 检查是否有文件部分
        if 'file' not in request.files:
            return jsonify({'error': 'No file part'}), 400

        file = request.files['file']

        # 如果用户没有选择文件，则返回错误
        if file.filename == '':
            return jsonify({'error': 'No selected file'}), 400

        # 确保文件扩展名为 .txt
        if not file.filename.endswith('.txt'):
            return jsonify({'error': 'Invalid file extension. Only .txt files are allowed.'}), 400

        # 生成新的文件名
        new_filename = f'word_for_{name}.txt'

        # 确保目标目录存在
        if not os.path.exists(target_directory):
            os.makedirs(target_directory)

        # 构建目标文件路径
        target_file_path = os.path.join(target_directory, new_filename)
        # 保存文件
        try:
            file.save(target_file_path)
            print(target_file_path)
            print(f"File '{file.filename}' saved to '{target_file_path}' successfully.")
            read_words_to_sql(target_file_path, name)
            return jsonify({'success': True}), 200
        except Exception as e:
            print(f"Error saving file: {e}")
            return jsonify({'error': 'Error saving file.'}), 500


def get_rank_data(aaa):
    conn = get_db_connection('db_user.sqlite')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT username, score FROM users ORDER BY score DESC LIMIT 4")
    top = cursor.fetchall()
    cursor = conn.cursor()
    cursor.execute("SELECT score FROM users WHERE username=?", (aaa,))
    user_score = cursor.fetchone()

    # 获取当前用户的排名
    if user_score:
        cursor.execute("SELECT COUNT(*) + 1 AS rank FROM users WHERE score > ?", (user_score['score'],))
        user_rank = cursor.fetchone()['rank']
    else:
        user_rank = None

    conn.close()
    rank_data = [dict(row) for row in top]

    return {
        "top_ranks": rank_data,
        "current_user": user_rank
    }


@bp.route('/get-rank-data', methods=['POST'])
def get_rank_data_route():
    aaa = request.form.get('name')
    print(aaa + 'rankrank')
    rank_data = get_rank_data(aaa)
    print(rank_data)
    return jsonify(rank_data)


@bp.route('/fetchword')
def fetchword():
    return render_template('fetchword.html')


@bp.route('/fetchword', methods=['POST'])
def fetchwords():
    data = request.get_json()
    if not data or 'username' not in data:
        return jsonify({'success': False, 'message': 'Invalid data'}), 400

    username = data.get('username')
    table_name = 'word_for_' + str(username)

    # 获取数据库连接
    conn = get_db_connection('db_words.sqlite')
    cursor = conn.cursor()

    # 执行查询
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?", (table_name,))

    # 获取结果
    result = cursor.fetchone()
    conn.close()
    print("发送了请求到我这里来")
    if result:
        print('招到了')
        return jsonify({'success': True, 'message': 'Table exists'})
    else:
        return jsonify({'success': False, 'message': 'Table does not exist'})
