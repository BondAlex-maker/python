class Category:
    def __init__(self, category):
        self.category = category
        self.balance = 0
        self.ledger = []

    def __str__(self):
        asterisk_half_len = ((30 - len(self.category)) // 2 - (len(self.category) % 2))
        title = ('*' * asterisk_half_len) + ('*' * (len(self.category) % 2)) + self.category + ('*' * asterisk_half_len)
        total = 0
        result = title + '\n'
        for entry in self.ledger:
            total += entry["amount"]
            description = entry['description'][:23]
            amount = f"{entry['amount']:.2f}"
            result_entry = description.ljust(23) + amount.rjust(7) + "\n"
            result += result_entry
        result += f"Total: {total:.2f}"
        return result

    def deposit(self, amount, description=""):
        self.balance += amount
        return self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.balance += amount
            self.ledger.append({"amount": -amount, "description": description})
            return True
        else:
            return False

    def get_balance(self):
        total = 0
        for entry in self.ledger:
            total += entry["amount"]
        return total

    def transfer(self, amount, category):
        total = 0
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {category.category}')
            category.deposit(amount, f'Transfer from {self.category}')
            return True
        else:
            return False

    def check_funds(self, amount):
        total = 0
        for entry in self.ledger:
            total += entry["amount"]
        if total < amount:
            return False
        else:
            return True


food = Category('Food')
food.deposit(1000, 'deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(500, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
clothing.withdraw(50, 'jeans')

# print(food)
# print(clothing)

categories_list = [food, clothing]


def create_spend_chart(categories):
    total = 0
    withdraw = {}
    for category in categories:
        for entry in category.ledger:
            total += entry["amount"] if entry["amount"] < 0 else 0
            withdraw[category.category] = withdraw.get(category.category, 0) + (
                entry["amount"] if entry["amount"] < 0 else 0
            )
    cat_names_list = []
    for key, val in withdraw.items():
        cat_names_list.append(list(key))

    percentage_list = []
    for key, val in withdraw.items():
        percent_spend = (1 if val == 0 else abs(val)) / abs(total)
        percentage_list.append(int(percent_spend * 100 // 10) * 10)
    result_str = 'Percentage spent by category\n'
    for percents_origin in range(100, -1, -10):
        spaces = (3 - len(str(percents_origin))) * ' '
        result_str += f'{spaces}{str(percents_origin)}| '
        for percent in percentage_list:
            result_str += "o  " if percent >= percents_origin else "   "
        result_str += '\n'
    result_str += '    ' + '-' * (len(cat_names_list) * 3 + 1) + '\n'

    longest = max(cat_names_list, key=len)
    index_longest = cat_names_list.index(longest)
    for i in range(len(longest)):
        result_str += '     '
        for name in cat_names_list:
            result_str += (name[i] + "  ") if i < len(name) else "   "
        if i < len(longest) - 1:
            result_str += '\n'

    return result_str


print(create_spend_chart(categories_list))
