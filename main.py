# CSC500 – Module 6 Portfolio Milestone
# Online Shopping Cart – ShoppingCart Class
# Author: Gabriel Ayefoumi Adoukonou

from datetime import datetime

SHOP_NAME = "Ayefoumi Online Shop"

#  Helpers
def divider():
    print("-" * 50)


def print_banner(customer_name, current_date):
    divider()
    print(f"  Welcome to {SHOP_NAME}!")
    print(f"  Customer : {customer_name}")
    print(f"  Date     : {current_date}")
    divider()
    print()


def print_goodbye(customer_name):
    divider()
    print(f"  Thank you for shopping at {SHOP_NAME}, {customer_name}!")
    print("  See you next time!")
    divider()


#  ItemToPurchase class
class ItemToPurchase:
    """Represents a single item in the shopping cart."""

    def __init__(self, item_name="none", item_price=0.0,
                 item_quantity=0, item_description="none"):
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity
        self.item_description = item_description

    def print_item_cost(self):
        total = self.item_price * self.item_quantity
        print(f"  {self.item_name} {self.item_quantity} @ ${self.item_price:.2f} = ${total:.2f}")

    def print_item_description(self):
        print(f"  {self.item_name}: {self.item_description}")


#  ShoppingCart class
class ShoppingCart:
    """Manages a customer's shopping cart session."""

    def __init__(self, customer_name="none", current_date="January 1, 2020"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []
        self.order_count = 0

    def add_item(self, item):
        """Adds an ItemToPurchase to the cart."""
        self.cart_items.append(item)
        self.order_count += 1

    def remove_item(self, item_name):
        """Removes an item by name. Prints message if not found."""
        for item in self.cart_items:
            if item.item_name.lower() == item_name.lower():
                self.cart_items.remove(item)
                print(f"  '{item_name}' removed from cart.")
                return
        print("  Item not found in cart. Nothing removed.")

    def modify_item(self, modified_item):
        """Modifies price, quantity, or description of an existing item."""
        for item in self.cart_items:
            if item.item_name.lower() == modified_item.item_name.lower():
                if modified_item.item_description != "none":
                    item.item_description = modified_item.item_description
                if modified_item.item_price != 0.0:
                    item.item_price = modified_item.item_price
                if modified_item.item_quantity != 0:
                    item.item_quantity = modified_item.item_quantity
                print(f"  '{item.item_name}' updated.")
                return
        print("  Item not found in cart. Nothing modified.")

    def get_num_items_in_cart(self):
        """Returns total quantity of all items in the cart."""
        return sum(item.item_quantity for item in self.cart_items)

    def get_cost_of_cart(self):
        """Returns total cost of all items in the cart."""
        return sum(item.item_price * item.item_quantity for item in self.cart_items)

    def print_total(self):
        """Prints the full cart summary with totals."""
        divider()
        print("  OUTPUT SHOPPING CART")
        divider()
        print(f"  {self.customer_name}'s Shopping Cart - {self.current_date}")
        if not self.cart_items:
            print("  SHOPPING CART IS EMPTY")
        else:
            print(f"  Number of Items: {self.get_num_items_in_cart()}")
            print()
            for item in self.cart_items:
                item.print_item_cost()
            print()
            print(f"  Total: ${self.get_cost_of_cart():.2f}")
        divider()

    def print_descriptions(self):
        """Prints each item's description."""
        divider()
        print("  OUTPUT ITEMS' DESCRIPTIONS")
        divider()
        print(f"  {self.customer_name}'s Shopping Cart - {self.current_date}")
        if not self.cart_items:
            print("  SHOPPING CART IS EMPTY")
        else:
            print("  Item Descriptions")
            for item in self.cart_items:
                item.print_item_description()
        divider()


    def print_receipt(self):
        """Prints the final receipt on checkout."""
        checkout_time = datetime.now().strftime("%I:%M %p")
        divider()
        print(f"  {SHOP_NAME}")
        print("  FINAL RECEIPT")
        divider()
        print(f"  Customer   : {self.customer_name}")
        print(f"  Date       : {self.current_date}")
        print(f"  Checked out: {checkout_time}")
        divider()
        if not self.cart_items:
            print("  SHOPPING CART IS EMPTY")
        else:
            print(f"  Number of Items: {self.get_num_items_in_cart()}")
            print()
            for item in self.cart_items:
                item.print_item_cost()
            print()
            print(f"  Order Total: ${self.get_cost_of_cart():.2f}")
        divider()
        print("  Thank you for your order!")
        divider()


#  Input validation helpers
def get_customer_name():
    while True:
        value = input("Please enter your name to get started:\n> ").strip()
        if not value:
            print("Error: Name cannot be empty. Please try again.")
        elif value.replace(" ", "").isdigit():
            print("Error: Name cannot be a number. Please try again.")
        else:
            return value.title()


def get_item_name(label="item"):
    while True:
        value = input(f"  Enter the {label} name:\n  > ").strip()
        if not value:
            print("  Error: Name cannot be empty.")
        elif value.replace(".", "").replace("-", "").isdigit():
            print("  Error: Name cannot be a number.")
        else:
            return value


def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("  Error: Value must be greater than 0.")
            else:
                return value
        except ValueError:
            print("  Error: Please enter a valid number (e.g. 3.99).")


def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("  Error: Value must be a whole number greater than 0.")
            else:
                return value
        except ValueError:
            print("  Error: Please enter a whole number.")


#  Menu
def print_menu(cart):
    while True:
        print()
        divider()
        print("  MENU")
        divider()
        print("  a - Add item to cart")
        print("  r - Remove item from cart")
        print("  c - Change item quantity")
        print("  i - Output items' descriptions")
        print("  o - Output shopping cart")
        print("  q - Quit")
        divider()
        choice = input("  Choose an option:\n  > ").strip().lower()
        print()

        if choice == "a":
            print("  --- Add Item ---")
            name  = get_item_name("item")
            desc  = input("  Enter the item description:\n  > ").strip() or "none"
            price = get_positive_float("  Enter the item price:\n  > ")
            qty   = get_positive_int("  Enter the item quantity:\n  > ")
            cart.add_item(ItemToPurchase(name, price, qty, desc))
            print(f"  '{name}' added to cart.")

        elif choice == "r":
            print("  --- Remove Item ---")
            name = input("  Enter the item name to remove:\n  > ").strip()
            cart.remove_item(name)

        elif choice == "c":
            print("  --- Change Item ---")
            name = input("  Enter the item name to modify:\n  > ").strip()
            print("  Leave blank to keep current value.")
            price_in = input("  New price (or Enter to skip):\n  > ").strip()
            qty_in   = input("  New quantity (or Enter to skip):\n  > ").strip()
            desc_in  = input("  New description (or Enter to skip):\n  > ").strip()
            price = float(price_in) if price_in else 0.0
            qty   = int(qty_in)     if qty_in   else 0
            desc  = desc_in         if desc_in  else "none"
            cart.modify_item(ItemToPurchase(name, price, qty, desc))

        elif choice == "i":
            cart.print_descriptions()

        elif choice == "o":
            cart.print_total()

        elif choice == "q":
            if cart.cart_items:
                print("  Generating your receipt...")
                print()
                cart.print_receipt()
            else:
                print("  No items in cart. Nothing to receipt.")
            break

        else:
            print("  Invalid option. Please choose a, r, c, i, o, or q.")


#  Main
def main():
    print()
    divider()
    print(f"  {SHOP_NAME}")
    divider()

    customer_name = get_customer_name()
    current_date  = datetime.now().strftime("%B %d, %Y")

    print()
    print_banner(customer_name, current_date)

    cart = ShoppingCart(customer_name, current_date)
    print_menu(cart)

    print()
    print_goodbye(customer_name)


if __name__ == "__main__":
    main()