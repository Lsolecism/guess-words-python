import sqlite3
import os


def define_words_level(a):
    if len(a) <= 3:
        return 1
    elif len(a) <= 5:
        return 2
    elif len(a) <= 7:
        return 3
    else:
        return 4


def read_words_to_sql(file_path, name):
    words = []
    nametable = 'word_for_'+name
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            parts = line.strip().split('\t', 1)
            if len(parts) == 2:
                word, explanation = parts
                level = define_words_level(word)
                words.append((word, level, explanation))
    batch_insert_words_to_sql(words, nametable)


def batch_insert_words_to_sql(words, name, batch_size=100):
    print(words)
    script_path = os.path.abspath(__file__)
    script_dir = os.path.dirname(script_path)
    predir = os.path.dirname(script_dir)
    print(predir)
    conn = sqlite3.connect(predir+'/db_words.sqlite')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    print(name)
    table_name = name

    delete_sql = f"DROP TABLE IF EXISTS {table_name}"
    cursor.execute(delete_sql)

    create_table_sql = f"""
    CREATE TABLE {table_name} (
          WordID INTEGER PRIMARY KEY AUTOINCREMENT,
         Word TEXT NOT NULL,
          DifficultyLevel INTEGER DEFAULT 1,
          words_CN TEXT
    );
    """
    cursor.execute(create_table_sql)
    print("删除数据lelelelelelel")
    insert_sql = f"INSERT INTO {table_name} (Word, DifficultyLevel, words_CN) VALUES (?, ?, ?)"
    try:
        for i in range(0, len(words), batch_size):
            batch = words[i:i + batch_size]
            cursor.executemany(insert_sql, batch)
            conn.commit()
            print(f"插入了 {i} 个单词")
    except Exception as e:
        print(f"数据插入失败: {e}")
    finally:
        conn.close()


