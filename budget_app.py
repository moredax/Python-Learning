class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = [] #contains list of transactions
    
    def deposit(self, amount, description=""): #appends deposit amount to ledger
        self.ledger.append({
            'amount': amount,
            'description': description
        })
    
    def withdraw(self, amount, description=""): #withdraws amount from ledger
        if self.check_funds(amount):
            self.ledger.append({
                'amount': -amount,
                'description': description
            })
            return True
        else: return False
    
    
    def get_balance(self): #returns current category balance
        
        balance = 0
        for item in self.ledger:
            balance += item['amount']
        
        return balance

    def transfer(self, amount, category): #Transfers money to another category
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category.name}")
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        else: return False
    
    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __str__(self):
        title = self.name.center(30, "*") + "\n"

        items = ""

        for item in self.ledger:
            description = item['description'] [:23]
            
            amount = f"{item['amount']:.2f}"

            items += f"{description:<23}{amount:>7}\n"
        
        total = f"Total: {self.get_balance()}"

        return (title + items + total)



def create_spend_chart(categories):

    spent = []
    total = 0

    for category in categories:

        amount = 0

        for item in category.ledger:

            if item['amount'] < 0:
                amount += abs(item['amount'])

        spent.append(amount)

        total += amount

    percentages = []

    for amount in spent:

        percent = int((amount / total) * 100)

        percent = percent // 10 * 10

        percentages.append(percent)

    chart = "Percentage spent by category\n"

    for i in range(100, -1, -10):

        chart += str(i).rjust(3) + "| "

        for percent in percentages:

            if percent >= i:
                chart += "o  "
            else:
                chart += "   "

        chart += "\n"

    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    longest = max(len(category.name) for category in categories)

    for i in range(longest):

        chart += "     "

        for category in categories:

            if i < len(category.name):
                chart += category.name[i] + "  "
            else:
                chart += "   "

        chart += "\n"

    return chart.rstrip("\n")

def test():
    food = Category('food')

    food.deposit(900, 'deposit')
    food.withdraw(45.67, 'milk, cereal, eggs, bacon, bread')

    car = Category('car')

    food.transfer(100, car)

    print(food.get_balance())

    print(car)

test()