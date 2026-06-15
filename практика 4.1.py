import sqlite3
conn = sqlite3.connect('Flypep.db')
cursor = conn.cursor()
cursor.execute("PRAGMA foreign_keys = ON")
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
     userid INTEGER PRIMARY KEY AUTOINCREMENT,
     UserName TEXT,
     email TEXT UNIQUE,
     age INTEGER,
     birth_date TEXT,
     gender TEXT
     )
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    theme_posts TEXT NOT NULL,
    count_likes INTEGER NOT NULL,
    count_dislikes INTEGER NOT NULL,
    count_comments INTEGER NOT NULL
    )
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS likes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    post_id INTEGER NOT NULL,
    create_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (userid) ON DELETE CASCADE,
    FOREIGN KEY (post_id) REFERENCES posts (id) ON DELETE CASCADE
    )
    ''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    post_id INTEGER NOT NULL,
    parent_comment_id INTEGER,
    content TEXT NOT NULL,
    count_likes INTEGER NOT NULL,
    count_dislikes INTEGER NOT NULL,
    create_at TEXT DEFAULT CURRENT_TIMESTAMP,
    update_at TEXT,
    FOREIGN KEY (user_id) REFERENCES users (userid) ON DELETE CASCADE,
    FOREIGN KEY (post_id) REFERENCES posts (id) ON DELETE CASCADE,
    FOREIGN KEY (parent_comment_id) REFERENCES comments (id) ON DELETE CASCADE
    )
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS groups (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    creator_id INTEGER NOT NULL,
    type TEXT DEFAULT 'public',
    members INTEGER NOT NULL,
    create_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (creator_id) REFERENCES users (userid) ON DELETE CASCADE
    )
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS group_members (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    group_id INTEGER NOT NULL,
    joined_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (userid) ON DELETE CASCADE,
    FOREIGN KEY (group_id) REFERENCES groups (id) ON DELETE CASCADE,
    UNIQUE (user_id, group_id)
    )
''')
#создание аккаунтов
users_data = [
    ('Feduc555','fedor_3000@mail.ru', 25,'12.02.2000','M'),
    ('SantaMemmory_09','SantaClaus_go900@gmail.com', 29,'28.12.2004','F'),
    ('Hell_Go0se:)','little_saint_james@list.com', 52,'20.01.1953', 'M')
]
cursor.executemany('''
INSERT OR IGNORE INTO users (UserName, email, age, birth_date, gender)
VALUES (?, ?, ?, ?, ?)''', users_data)
conn.commit()
cursor.execute('SELECT userid, UserName, email, age, birth_date, gender From users')
db_user = cursor.fetchall()
#информация об аккаунтах пользователя
print('Список пользователей:')
print()
for user in db_user:
    print(f'Id: {user[0]}')
    print(f'Имя: {user[1]}')
    print(f'Email: {user[2]}')
    print(f'Возраст: {user[3]}')
    print(f'Дата рождения: {user[4]}')
    print(f'Пол: {user[5]}')
    print()
#создание постов
posts_data = [
    (1, 'Привет мир!!', 0, 0, 0),
    (2, 'Сегодня утром пью чая, а вы что пьете сегодня?)', 0, 0, 0),
    (2, 'Как же эта работа меня убивает, хочу на отдых, предложите куда поехать;)', 0, 0, 0),
    (3, 'А какой по итогу сюжет Five Nights At Fredy????', 0, 0, 0)
]
cursor.executemany('''
INSERT INTO posts (user_id, theme_posts, count_likes, count_dislikes, count_comments)
VALUES (?, ?, ?, ?, ?)
''', posts_data)
print(f'Добавлено постов: {cursor.rowcount}')
#расставление лайков
likes_data = [
    (2, 1), #1-ая поз-ия какой пользователь, 2-ая поз-ия какой пост лайкает
    (1, 3),
    (1, 2),
    (3, 1)
]
cursor.executemany('''
INSERT INTO likes (user_id, post_id)
VALUES (?, ?)
''', likes_data)
print(f'Добавлено лайков: {cursor.rowcount}')
cursor.execute('''
UPDATE posts SET count_likes = (
SELECT COUNT (*) FROM likes WHERE likes.post_id = posts.id
    )
''')
conn.commit()
#создание коммментариев
comments_data = [
    (1, 3, None, 'Интересный ты пост сделал, и ты практические во всем прав, кроме того, что Виллиам Афтон жив, я уверен , что он мертв', 0, 0),
    (3, 1, None, 'Привет Интернет!!3>', 0, 0),
    (2, 1, None, 'Кто-хочет научится программировать на всех языках заходите на сайт Питон_не_Рулит.com', 0, 0)
]
cursor.executemany('''
INSERT INTO comments (user_id, post_id, parent_comment_id, content, count_likes, count_dislikes)
VALUES (?, ?, ?, ?, ?, ?)''', comments_data)
print(f'Добавлено комментариев: {cursor.rowcount}')
#создание групп
cursor.execute('''
INSERT INTO groups (name , description, creator_id, members)
VALUES (?, ?, ?, ?)''', ('Протокол ООО тмыв.exe', 'Супер вингс', 1, 1))
group_id = cursor.lastrowid
print(f'Создана группа с Id: {group_id}')
#Добавление участников в группы
members_data = [
    (1, group_id),
    (2, group_id),
    (3, group_id)
]
cursor.executemany('''
INSERT INTO group_members (user_id, group_id)
VALUES (?, ?)''', members_data)
print(f'Добавлено участников группы: {cursor.rowcount}')
#Обновление счетчика участников в группе
cursor.execute('''
UPDATE groups SET members = (
SELECT COUNT (*) FROM group_members WHERE group_members.group_id = groups.id)
WHERE id = ?''', (group_id,))
conn.commit()

print('Итоговая статистика:')
print()
cursor.execute('SELECT COUNT (*) FROM users')
print(f'Пользователей: {cursor.fetchone()[0]}')
cursor.execute('SELECT COUNT (*) FROM posts')
print(f'Постов: {cursor.fetchone()[0]}')
cursor.execute('SELECT COUNT (*) FROM likes')
print(f'Лайков: {cursor.fetchone()[0]}')
cursor.execute('SELECT COUNT (*) FROM comments')
print(f'Комментарии: {cursor.fetchone()[0]}')
cursor.execute('SELECT COUNT (*) FROM groups')
print(f'Группы: {cursor.fetchone()[0]}')
cursor.execute('SELECT COUNT (*) FROM group_members')
print(f'Участники групп: {cursor.fetchone()[0]}')
conn.close()
