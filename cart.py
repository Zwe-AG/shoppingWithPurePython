from menu import MenuList


# ユーザーがオーダーしてる商品をCartというクラスを作成してデータを管理する
class Cart:
    def __init__(self):
        self.orderList = []
        self.total = 0

    #ユーザーが買った商品をオーダーレストに導入する 
    def addOrder(self, name, quantity,menus):
        quantity = int(quantity)  # 入力を整数に変換
        for item in menus:
            if item["name"] == name:
                if item["quantity"] >= quantity:  # 在庫チェック
                    price = int(item["money"])
                    tax = (price * 0.10)+price # 税金で値段を変える
                    subtotal = tax * quantity
                    # オーダーを導入する
                    self.orderList.append({
                        "name": name,
                        "quantity": quantity,
                        "price": price,
                        "subtotal": int(subtotal)
                    })
                    self.total += subtotal
                    # 在庫を減らす
                    item["quantity"] -= quantity
                    print(f"✅ {name} を {quantity} 個カートに追加しました！")
                else:
                    print(f"❌ {name} の在庫が足りません (在庫: {item['quantity']})")
                break
        else:
            print("❌ その商品は存在しません。")


# ユーザーが買った商品の名前と値段をレシートに提示される
class Bill:
    def __init__(self, cart):
        # cart の中身をコピー
        self.orderList = cart.orderList
        self.total = cart.total
        
    # レシートに提示される
    def billPrint(self):
        bill_text = []
        bill_text.append("\n🧾 ====== Bill ======\n")
        for item in self.orderList:
            unit_price = int(item["price"])  # 税込単価
            bill_text.append(f"{item['name']} (単価: {unit_price}円) x {item['quantity']} = {item['subtotal']}円\n")
        bill_text.append("----------------------\n")
        bill_text.append(f"合計(税込): {self.total}円\n")
        bill_text.append("======================\n")
        return "".join(bill_text)

    # レシートをファイルという奴を使って保存される
    def saveBill(self, filename="bill.txt"):
        bill_content = self.billPrint()
        with open(filename, "w", encoding="utf-8") as f:
            f.write(bill_content)
        print(f"✅ 請求書を {filename} に保存しました！")


