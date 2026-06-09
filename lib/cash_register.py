#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        # validate discount
        if isinstance(discount, int) and 0 <= discount <= 100:
            self.discount = discount
        else:
            print("Not valid discount")
            self.discount = 0

        self.total = 0
        self.items = []
        self.previous_transactions = []

    def add_item(self, item, price, quantity=1):
        # update total
        self.total += price * quantity
        # add items to list
        for _ in range(quantity):
            self.items.append(item)
        # record transaction
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity
        })

    def apply_discount(self):
        if self.discount > 0 and self.total > 0:
            discount_amount = self.total * (self.discount / 100)
            self.total -= discount_amount
            print(f"After the discount, the total comes to ${int(self.total)}.")
        else:
            print("There is no discount to apply.")

    def void_last_transaction(self):
        if self.previous_transactions:
            last_transaction = self.previous_transactions.pop()
            # subtract from total
            self.total -= last_transaction["price"] * last_transaction["quantity"]
            # remove items
            for _ in range(last_transaction["quantity"]):
                if last_transaction["item"] in self.items:
                    self.items.remove(last_transaction["item"])
        else:
            print("There is no transaction to void.")
