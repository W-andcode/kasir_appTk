import pymysql
from database.config import DB_HOST, DB_PASS, DB_USER

class database:
    def __init__(self, db):
        self.host = DB_HOST
        self.user = DB_USER
        self.pwd = DB_PASS
        self.db = db #nama DB di main.py

    def get_connection(self):
        return pymysql.connect(
            host=self.host,
            user=self.user,
            password=self.pwd,
            db=self.db
        )

    