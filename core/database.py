import sqlite3
import datetime

class DatabaseManager:
    def __init__(self, db_name="aegis_data.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self._create_table()

    def _create_table(self):
        # إنشاء جدول ذكي لتخزين النتائج
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                target TEXT,
                module TEXT,
                result TEXT,
                timestamp DATETIME
            )
        ''')
        self.conn.commit()

    def save_result(self, target, module, result):
        timestamp = datetime.datetime.now()
        self.cursor.execute("INSERT INTO scans (target, module, result, timestamp) VALUES (?, ?, ?, ?)",
                            (target, module, result, timestamp))
        self.conn.commit()

    def get_history(self, target):
        self.cursor.execute("SELECT module, result, timestamp FROM scans WHERE target=?", (target,))
        return self.cursor.fetchall()
