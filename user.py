import sqlite3,random,string
from datetime import datetime

# データベース接続
connnectDB = sqlite3.connect("admin&user.db")
cur = connnectDB.cursor()


class User:
    def __init__(self):
        self.userList  = []

    # データベースでユーザーがアカウントを登録する
    def accountCreate(self,name,email,password):
        cur.execute("DROP TABLE IF EXISTS userAccount")
        cur.execute("""
        CREATE TABLE userAccount (
            user_id TEXT PRIMARY KEY,
            name TEXT,
            email TEXT,
            password TEXT,
            date TEXT
        )
        """)
        # ID　を重ねないように　randon という　library を使って作る
        user_id = "A" + ''.join(random.choices(string.digits,k=6))
        # Datetime　という　library を使って正しく時間と日を提示
        date  = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cur.executemany(
        "INSERT INTO userAccount (user_id, name, email, password, date) VALUES (?, ?, ?, ?, ?)",
        [(user_id, name, email, password, date)])
        connnectDB.commit()

# メールアドレスとパスワード使ってログインする
    def login(self, email, password):
        # データベースからメールアドレスとパスワードを合わせてデータを出す
        cur.execute("SELECT * FROM userAccount WHERE email=? AND password=?",
                    (email,password))
        result = cur.fetchone()
        return result 
