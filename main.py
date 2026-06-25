from admin import Admin
from user import User
from menu import Menu,MenuList
from cart import Cart,Bill
import sys

while True:
    print("""
        管理者(Admin) ですか？ ユーザー(User) ですか？
        管理者なら 「1」と入力してください
        ユーザーなら 「2」と入力してください
        """)
    beAdminOrUser = input("管理者ですか？ユーザーですか？ (1 または 2 を入力してください) : ")
    if beAdminOrUser == "1":
        name = input("管理者の名前 : ")
        email = input("管理者のメール : ")
        password = input("パスワード : ")
        obj = Admin()
        obj.accountCreate(name,email,password)
        print("✅ あなたの管理者アカウントは作成済みです")
        break
    elif beAdminOrUser == "2":
        name = input("ユーザーの名前 : ")
        email = input("ユーザーのメール : ")
        password = input("パスワード : ")
        obj = User()
        obj.accountCreate(name,email,password)
        print("✅あなたのユーザーアカウントは作成済みです")
        break

while True:
    print("""
        あなたは管理者ですか？それとも利用者ですか？
        管理者 (a) ／ ユーザー (u) ／ 終了 (q)
    """)
    choice = input("選択: ")
    if choice == "a":
        email = input("管理者のメール : ")
        password = input("パスワード : ")
        obj = Admin()
        admin = obj.login(email,password)
        if admin:
            print(f"🎉 Welcome {admin[1]} !")
            while True :
                name = input("商品名前: ")
                # --- 例外処理 ---
                try:
                    price = int(input("値段 : "))
                    quantity = int(input("在庫数 : "))
                except ValueError:
                    print("❌ 値段と在庫数は数字で入力してください。")
                    continue  # もう一度入力させる
                menuObj = Menu()
                menuObj.addMenu(name,price,quantity)
                moreAddMenu = input("さらに商品を追加しますか？ (y/n): ")
                if moreAddMenu == "y":
                    continue
                elif moreAddMenu == "n":
                    break
        else:
            print("❌ 入力された管理者情報は正しくありません。")
    elif choice == "u":
        email = input("ユーザーなメール : ")
        password = input("パスワード : ")
        obj = User()
        user = obj.login(email,password)
        if user:  
            print(f"🎉 Welcome {user[1]}!")   
            menus = MenuList()
            Menu.loadMenus()  # 最新のメニューを CSV から読み込み
            menus.get_menuList() # メニューを CSV から提示
            cartObj = Cart()
            while True :
                name = input("商品の名前 : ")
                # --- 例外処理 ---
                try:
                    quantity = int(input("個数 : "))
                except ValueError:
                    print("❌ 個数は数字で入力してください。")
                    continue  # もう一度入力させる
                menus = Menu.loadMenus()
                cartObj.addOrder(name,quantity,menus)
                another = input("さらに商品を追加しますか？ (y/n):")
                if another == "y":
                    continue
                elif another == "n":
                    billObj =  Bill(cartObj)
                    print(billObj.billPrint())
                    billObj.saveBill()
                    sys.exit("👋 ありがとうございました！またお越しください😊")
        else:
            print("❌ 入力されたユーザー情報は正しくありません。")
    elif choice == "q":
        print("👋😊 さようなら！良い一日をお過ごしください！")
        break
