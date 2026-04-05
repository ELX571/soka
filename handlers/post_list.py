from db.bootstrap import ensure_postings_seeded
from db.connect import DBManager
from utils.http import response


def post_list():
    try:
        ensure_postings_seeded()
        with DBManager() as cur:
            cur.execute(
                """
                SELECT *
                FROM postings
                ORDER BY id
                """
            )
            posts = cur.fetchall()
    except Exception:
        body = """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Posts</title>
        </head>
        <body>
            <div class="container">
                <h1>Postlar ro'yxati</h1>
                <p>Bazaga ulanishda xatolik yuz berdi.</p>
                <p>Quyidagi qadamlardan birini bajaring:</p>
                <ol>
                    <li><code>docker compose up -d</code></li>
                    <li><code>./venv/bin/python db/migrate.py</code></li>
                    <li>Sahifani qayta yuklang</li>
                </ol>
            </div>
        </body>
        </html>
        """
        return response(body)

    body = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Posts</title>
    </head>
    <body>
        <div class="container">
            <h1>Postlar ro'yxati</h1>
    """

    if posts:
        for post in posts:
            body += f"""
            <div class="post">
                <h2>{post[1]}</h2>
                <p>{post[2]}</p>
            </div>
            """
    else:
        body += "<p>Hozircha postlar mavjud emas.</p>"

    body += """
        </div>
    </body>
    </html>
    """
    return response(body)
