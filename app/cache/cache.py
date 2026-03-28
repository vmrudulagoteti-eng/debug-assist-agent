import sqlite3, time

class LLMCache:
    def __init__(self, path):
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self._init()

    def _init(self):
        c = self.conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS llm_solutions (
                fingerprint TEXT PRIMARY KEY,
                norm TEXT,
                llm_solution TEXT,
                timestamp REAL
            )
        """)
        self.conn.commit()

    def get(self, fp):
        c = self.conn.cursor()
        c.execute("SELECT fingerprint, norm, llm_solution, timestamp FROM llm_solutions WHERE fingerprint=?", (fp,))
        r = c.fetchone()
        return None if not r else {"fingerprint": r[0], "norm": r[1], "llm_solution": r[2], "timestamp": r[3]}

    def upsert(self, fp, norm, sol):
        ts = time.time()
        c = self.conn.cursor()
        c.execute("""
            INSERT INTO llm_solutions (fingerprint, norm, llm_solution, timestamp)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(fingerprint)
            DO UPDATE SET norm=excluded.norm, llm_solution=excluded.llm_solution, timestamp=excluded.timestamp
        """, (fp, norm, sol, ts))
        self.conn.commit()
