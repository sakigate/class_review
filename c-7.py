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
        if self.age <= 3:
            entry_fee = 0
        elif self.age >3 and self.age < 20:
            entry_fee = 1000
        elif self.age >= 20 and self.age < 65:
            entry_fee = 1500
        elif self.age >= 65 and self.age < 75:
            entry_fee = 1200
        else:
            entry_fee = 500
        return entry_fee
    

    def info_csv(self):
        return f"{self.full_name()}\t{self.age}\t{self.entry_fee()}\t"


ken = Customer(first_name="Ken", family_name="Tanaka", age=15)
tom = Customer(first_name="Tom", family_name="Ford", age= 57)
ieyasu = Customer(first_name="Ieyasu", family_name="Tokugawa", age=75)
michelle = Customer(first_name="Michelle", family_name="Tanner", age=3)

customers = [ken, tom, ieyasu, michelle]

# 以降で各問のコードを追加していく

#C-7. 単一顧客の情報取得形式の追加その1
for customer in customers:
    print(customer.info_csv())

