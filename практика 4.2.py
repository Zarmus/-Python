import sqlite3
import os

# Закрываем соединение если оно открыто
try:
    conn.close()
except:
    pass

# Удаляем файл базы данных
if os.path.exists('system_read.db'):
    os.remove('system_read.db')
    print("Старый файл базы данных удален")

# Создаем новое соединение (файл создастся заново)
conn = sqlite3.connect('system_read.db')
cursor = conn.cursor()
cursor.execute('PRAGMA foreign_keys = ON')


cursor.execute('''
CREATE TABLE IF NOT EXISTS publishers (
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
phone TEXT,
website TEXT,
address TEXT
    )
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS authors (
id INTEGER PRIMARY KEY AUTOINCREMENT, 
first_name TEXT,
last_name TEXT,
birth_date TEXT,
country TEXT
    )
 ''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS genres (
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
description TEXT
)
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS book (
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL,
published_id INTEGER NOT NULL,
publication_year INTEGER,
pages INTEGER,
description TEXT,
total_copies INTEGER DEFAULT 1,
available_copies INTEGER DEFAULT 1,
FOREIGN KEY (published_id) REFERENCES publishers (id) ON DELETE CASCADE
    )
''')
#связь автора и книги
cursor.execute('''
CREATE TABLE IF NOT EXISTS books_authors (
book_id INTEGER NOT NULL,
author_id INTEGER NOT NULL,
author_order INTEGER DEFAULT 1,
FOREIGN KEY (book_id) REFERENCES book (id) ON DELETE CASCADE,
FOREIGN KEY (author_id) REFERENCES authors (id) ON DELETE CASCADE,
PRIMARY KEY (book_id, author_id)
)
''')
#связь книги и жанра
cursor.execute('''
CREATE TABLE IF NOT EXISTS books_genres (
book_id INTEGER NOT NULL,
genre_id INTEGER NOT NULL,
FOREIGN KEY (book_id) REFERENCES book (id) ON DELETE CASCADE,
FOREIGN KEY (genre_id) REFERENCES genres (id) ON DELETE CASCADE,
PRIMARY KEY (book_id, genre_id)
)
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS reader (
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
birth_date TEXT,
phone TEXT,
email TEXT,
address TEXT
    )
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS employees (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 name TEXT,
 position TEXT,
 phone TEXT
  )
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS book_delivery (
id INTEGER PRIMARY KEY AUTOINCREMENT,
book_id INTEGER NOT NULL,
reader_id INTEGER NOT NULL,
employee_id INTEGER,
due_date TEXT NOT NULL,
return_date TEXT,
status TEXT DEFAULT 'active',
FOREIGN KEY (book_id) REFERENCES book (id) ON DELETE CASCADE,
FOREIGN KEY (reader_id) REFERENCES reader (id) ON DELETE CASCADE,
FOREIGN KEY (employee_id) REFERENCES employees (id) ON DELETE SET NULL
    )
''')
#создание книжных изданий
publishers_data = [
    ('Write_Ep', '+7(923)-234-54-12', 'write_ep_super.com'),
    ('THAJ', '+7(977)-777-52-67', 'this_is_not_a_joke.ru'),
    ('CALL_WRITER', '+7(912)-420-42-22', 'CALL_WW-WRITER.ru')
]
cursor.executemany('''
INSERT INTO publishers(name, phone, website)
VALUES (?, ?, ?)
''', publishers_data)
authors_data = [
    ('William', 'Afton', '1987-01-12', 'USA'),
    ('Elliot', 'Ludwig', '1918-05-23', 'GREAT BRITAIN'),
    ('Marty', 'Supreme', '1967-09-10', 'USA')
]
cursor.executemany('''
INSERT INTO authors(first_name, last_name, birth_date, country)
VALUES (?, ?, ?, ?)
''', authors_data)
genres_data = [
    ('Роман', 'Художественное произведение большого объема'),
    ('Детектив', 'Жанр, описывающий расследование преступлений'),
    ('Фантастика', 'Жанр о вымышленных мирах и технологиях')
]
cursor.executemany('''
INSERT INTO genres(name, description)
VALUES (?, ?)
''', genres_data)
books_data = [
    ('Граф Монте-Кристо', 1, 2022, 1264, 'Приключенческий роман', 12, 12),
    ('Преступление и наказание', 2, 2019, 600, 'Психологический роман', 14, 14),
    ('1984', 3, 2021, 400, 'Роман-антиутопия', 8, 9)
]
cursor.executemany('''
INSERT INTO book(name, published_id, publication_year, pages, description, total_copies, available_copies)
VALUES (?, ?, ?, ?, ?, ?, ?) 
''', books_data)
books_genres_data = [
    (1,1), #книга - 1, жанр - 1
    (2,2),
    (3,3)
]
cursor.executemany('''
INSERT OR IGNORE INTO books_genres(book_id, genre_id)
VALUES (?, ?)''', books_genres_data)
readers_data = [
    ('Алексей Березцев', '1990-05-15', '+7(939)-123-45-67', 'www_KO@mail.ru', 'Москва, ул. Ленина, 1'),
    ('Федор Норманов', '1985-10-20', '+7(909)-765-43-21', 'fedPort@mail.ru', 'СПб, Невский пр., 10'),
    ('Роман Андреевич', '2000-03-08', '+7(913)-555-35-35', 'remem_dok@mail.ru', 'Казань, ул. Пушкина, 5')
]
cursor.executemany('''
INSERT INTO reader(name, birth_date, phone, email, address)
VALUES (?, ?, ?, ?, ?)
''', readers_data)
employees_data = [
    ('Владимир Хохлов', 'Библиотекарь', '+7(915)-123-56-90'),
    ('Григорий Тарасович', 'Администратор', '+7(958)-095-45-69')
]
cursor.executemany('''
INSERT INTO employees(name, position, phone)
VALUES (?, ?, ?)''', employees_data)
delivery_data = [
    (1, 1, 1, '2025-10-22', None, 'active'),
    (2, 2, 1, '2026-01-12', '2026-02-12', 'returned')
]
cursor.executemany ('''
INSERT INTO book_delivery(book_id, reader_id, employee_id, due_date, return_date, status)
VALUES (?, ?, ?, ?, ?, ?)
''', delivery_data)
conn.commit()

print('Взаимосвязи:')
print()
#Какие книги у читателей сейчас(активные выдачи)
print('Книги на руках у читателей(сейчас):')
#откуда будем брать book_delivery
#соединяем с таблицей reader

#Берем из book_delivery поле reader_id = 1
#Ищем в таблице reader запись с id = 1
#Добавляем имя этого читателя к результату

#JOIN - добавляем информацию о книге
#Соединяем с таблице book чтобы узнать название книги

#WHERE - фильтруем только активные выдачи
#Оставляем только те записи, где статус active (книга еще не возвращена)
cursor.execute('''
    SELECT reader.name, book.name, book_delivery.due_date
    FROM book_delivery
    JOIN reader ON book_delivery.reader_id = reader.id
    JOIN book ON book_delivery.book_id = book.id
    WHERE book_delivery.status = 'active'
''')
for row in cursor.fetchall():
    print(f'{row[1]} => {row[0]} (вернуть до {row[2]})')

# Какую книгу и какой читатель брал
print('История выдачи книг:')
cursor.execute('''
    SELECT reader.name, book.name, book_delivery.status
    FROM book_delivery
    JOIN reader ON book_delivery.reader_id = reader.id
    JOIN book ON book_delivery.book_id = book.id
''')
for row in cursor.fetchall():
    status = 'В библиотеке' if row[2] == 'returned' else 'На руках'
    print(f'{row[0]} брал(а) "{row[1]}" — {status}')

#Кто написал книги
print('Кто написал книги:')
#authors.first_name || ' ' || authors.last_name
#верхняя строка означает, что имя и фамилю автора разделяем пробелом
cursor.execute('''
    SELECT book.name, authors.first_name || ' ' || authors.last_name
    FROM book
    JOIN books_authors ON book.id = books_authors.book_id
    JOIN authors ON books_authors.author_id = authors.id
''')
for row in cursor.fetchall():
    print(f'{row[0]} => {row[1]}')

#Книги и их жанры
print('Жанр книг:')
cursor.execute('''
    SELECT book.name, genres.name
    FROM book
    JOIN books_genres ON book.id = books_genres.book_id
    JOIN genres ON books_genres.genre_id = genres.id
''')
for row in cursor.fetchall():
    print(f'{row[0]} => {row[1]}')

#Какие книги издали издательства
print('Книги и издательства:')
cursor.execute('''
    SELECT book.name, publishers.name
    FROM book
    JOIN publishers ON book.published_id = publishers.id
''')
for row in cursor.fetchall():
    print(f'{row[0]} => {row[1]}')

#Кто выдавал книги
print('Кто выдал книги:')
cursor.execute('''
    SELECT employees.name, reader.name, book.name
    FROM book_delivery
    JOIN employees ON book_delivery.employee_id = employees.id
    JOIN reader ON book_delivery.reader_id = reader.id
    JOIN book ON book_delivery.book_id = book.id
''')
for row in cursor.fetchall():
    print(f' {row[0]} выдал(а) "{row[2]}" читателю {row[1]}')

