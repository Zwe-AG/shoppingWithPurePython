import os,csv
import random,string
from datetime import datetime

class Menu:
    # 商品一覧を保存する CSV ファイル
    FILE_NAME = "menus.csv" 
    
    # 全インスタンスで共有
    menus = []

    @classmethod
    def loadMenus(cls):
        """CSV ファイルから読み込む"""
        if os.path.exists(cls.FILE_NAME):
            with open(cls.FILE_NAME, "r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)
                cls.menus = []
                for row in reader:
                    row["price"] = int(row["money"])
                    row["quantity"] = int(row["quantity"])
                    cls.menus.append(row)
                return cls.menus

    @classmethod
    def saveMenus(cls):
        """CSV ファイルに保存"""
        with open(cls.FILE_NAME, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["Product Id","name","money","quantity","date"])
            writer.writeheader()
            writer.writerows(cls.menus)
            
            
    #   新しいオーダーを導入する
    @classmethod
    def addMenu(cls,name,price,quantity):
        # ID key 重ねないようにrandom という奴使用してID作る
        menu_id = "M" + ''.join(random.choices(string.digits,k=3))
        cls.menus.append(
            {
                "Product Id":menu_id, 
                "name":name,
                "money":price,
                "quantity":int(quantity),
                "date" :  datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
        cls.saveMenus()


class MenuList:
        @staticmethod
        def get_menuList():
            print("\n📋 ====== 商品一覧 ======")
            # for loop　を使って　商品を提示
            for item in Menu.menus:
                print(f"🆔 {item['Product Id']} | 🍴 {item['name']} | 💴 {item['money']}円 | 📦 在庫: {item['quantity']}")
            print("=========================\n")
        

