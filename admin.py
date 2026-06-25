import sqlite3,random,string
from datetime import datetime

connnectDB = sqlite3.connect("admin&user.db")
cur = connnectDB.cursor()

# 管理者のアカウントの登録
class Admin:
    def __init__(self):
        self.adminList  = []

    # データベースで管理者がアカウントを登録する
    def accountCreate(self,name,email,password):
        cur.execute("DROP TABLE IF EXISTS adminAccount")
        cur.execute("""
        CREATE TABLE adminAccount (
            admin_id TEXT PRIMARY KEY,
            name TEXT,
            email TEXT,
            password TEXT,
            date TEXT
        )
        """)
        # ID　を重ねないように　randon という　library を使って作る
        admin_id = "A" + ''.join(random.choices(string.digits,k=6))
        # Datetime　という　library を使って正しく時間と日を提示
        date  = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cur.executemany(
        "INSERT INTO adminAccount (admin_id, name, email, password, date) VALUES (?, ?, ?, ?, ?)",
        [(admin_id, name, email, password, date)])
        connnectDB.commit()
        
    # メールアドレスとパスワード使ってログインする
    def login(self, email, password):
        # データベースからメールアドレスとパスワードを合わせてデータを出す
        cur.execute("SELECT * FROM adminAccount WHERE email=? AND password=?",
                    (email,password))
        result = cur.fetchone()
        return result 


        
