from ast import Return


class Customer:
    # 各問のコードが期待通り動作するように実装
    def __init__(self, first_name, family_name, age):
        self.first_name = first_name
        self.family_name = family_name
        self.age = age
    

    def full_name(self):
        return f"{self.first_name} {self.family_name}"
    

    def entry_fee(self):
        if self.age < 20:
            entry_fee = 1000
        elif self.age >= 20 and self.age < 65:
            entry_fee = 1500
        else:
            entry_fee = 1200
        return entry_fee
    

    def info_csv(self):
        return f"{self.full_name()}, {self.age},{self.entry_fee()}"



ken = Customer(first_name="Ken", family_name="Tanaka", age=15)
tom = Customer(first_name="Tom", family_name="Ford", age= 57)
ieyasu = Customer(first_name="Ieyasu", family_name="Tokugawa", age=75)

customers = [ken, tom, ieyasu]

# 以降で各問のコードを追加していく

#C-1. フルネームを取得できる
for customer in customers:
    print(customer.full_name())

#C-2. 年齢という概念の追加
for customer in customers:
    print(customer.age)

#C-3. 年齢に応じた適切な入場料(entry_fee)を計算できる
for customer in customers:
    print(customer.entry_fee())

#C-4. 単一の顧客情報をCSV形式で取得できる
for customer in customers:
    print(customer.info_csv())

