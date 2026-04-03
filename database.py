import aiosqlite

DB_PATH = "iso_bot.db"


async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id    INTEGER PRIMARY KEY,
                username   TEXT,
                first_name TEXT,
                joined_at  TEXT DEFAULT (datetime('now'))
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS matrix_orders (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id    INTEGER,
                birth_date TEXT,
                full_name  TEXT,
                product    TEXT DEFAULT 'matrix',
                status     TEXT DEFAULT 'pending',
                ordered_at TEXT DEFAULT (datetime('now'))
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS profile_requests (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id      INTEGER,
                birth_date   TEXT,
                requested_at TEXT DEFAULT (datetime('now'))
            )
        """)
        await db.commit()


async def add_user(user_id: int, username: str, first_name: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT OR IGNORE INTO users (user_id, username, first_name) VALUES (?, ?, ?)",
            (user_id, username, first_name),
        )
        await db.commit()


async def add_matrix_order(user_id: int, birth_date: str, full_name: str, product: str = "matrix"):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT INTO matrix_orders (user_id, birth_date, full_name, product) VALUES (?, ?, ?, ?)",
            (user_id, birth_date, full_name, product),
        )
        await db.commit()


async def add_profile_request(user_id: int, birth_date: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT INTO profile_requests (user_id, birth_date) VALUES (?, ?)",
            (user_id, birth_date),
        )
        await db.commit()


async def get_stats():
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute("SELECT COUNT(*) FROM users")
        users_count = (await cur.fetchone())[0]

        cur = await db.execute("SELECT COUNT(*) FROM matrix_orders")
        total_orders = (await cur.fetchone())[0]

        cur = await db.execute("SELECT COUNT(*) FROM matrix_orders WHERE status = 'pending'")
        pending = (await cur.fetchone())[0]

        return users_count, total_orders, pending


async def get_all_users():
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute("SELECT user_id FROM users")
        return [row[0] for row in await cur.fetchall()]
