import os

from db.connect import DBManager


DEFAULT_POSTS = [
    (
        "Socket server bilan birinchi post",
        "Bu sahifa PostgreSQL dagi postlar ro'yxatini oddiy HTML ko'rinishida chiqaradi.",
    ),
    (
        "Ikkinchi post",
        "Agar jadval bo'sh bo'lsa, ushbu boshlang'ich postlar avtomatik qo'shiladi.",
    ),
    (
        "Uchinchi post",
        "Endi GET / so'rovi tayyor ma'lumot bilan ishlashini tekshirishingiz mumkin.",
    ),
]


def ensure_postings_seeded():
    engine = os.getenv("DB_ENGINE", "sqlite").lower()
    create_table_sql = """
        CREATE TABLE IF NOT EXISTS postings
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """
    insert_sql = """
        INSERT INTO postings (title, content)
        VALUES (?, ?)
    """

    if engine == "postgres":
        create_table_sql = """
            CREATE TABLE IF NOT EXISTS postings
            (
                id SERIAL PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                content TEXT NOT NULL
            )
        """
        insert_sql = """
            INSERT INTO postings (title, content)
            VALUES (%s, %s)
        """

    with DBManager() as cur:
        cur.execute(create_table_sql)
        cur.execute("SELECT COUNT(*) FROM postings")
        posts_count = cur.fetchone()[0]

        if posts_count:
            return

        cur.executemany(
            insert_sql,
            DEFAULT_POSTS,
        )
