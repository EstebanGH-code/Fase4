import tkinter as tk
from tkinter import ttk, messagebox

# ==================================================
# BASE CLASS
# ==================================================
class Product:

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def description(self):
        return f"{self.name} - ${self.price:.2f}"

    def calculate_discount(self, discount, coupon=0, premium_customer=False):

        total_discount = discount + coupon

        if premium_customer:
            total_discount += 5

        return self.price * (total_discount / 100)

    def calculate_final_price(self, discount=0, coupon=0, premium_customer=False):

    discount_amount = self.calculate_discount(
        discount,
        coupon,
        premium_customer
    )

    return self.price - discount_amount


# ==================================================
# ELECTRONIC PRODUCT
# ==================================================
class ElectronicProduct(Product):

    def description(self):
        return f"Electronic: {self.name} | ${self.price:.2f}"

    def calculate_discount(self, discount, coupon=0, premium_customer=False):

        total_discount = discount + coupon + 10

        if premium_customer:
            total_discount += 5

        return self.price * (total_discount / 100)


# ==================================================
# FOOD PRODUCT
# ==================================================
class FoodProduct(Product):

    def description(self):
        return f"Food: {self.name} | ${self.price:.2f}"

    def calculate_discount(self, discount, coupon=0, premium_customer=False):

        total_discount = discount + coupon

        if premium_customer:
            total_discount += 5

        if total_discount > 20:
            total_discount = 20

        return self.price * (total_discount / 100)


# ==================================================
# CLOTHING PRODUCT
# ==================================================
class ClothingProduct(Product):

    def description(self):
        return f"Clothing: {self.name} | ${self.price:.2f}"

    def calculate_discount(self, discount, coupon=0, premium_customer=False):

        total_discount = discount + coupon

        if premium_customer:
            total_discount += 10

        return self.price * (total_discount / 100)


# ==================================================
# SHOPPING CART
# ==================================================
class ShoppingCart:

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

   def get_total(self, discount=0, coupon=0, premium_customer=False):

    total = 0

    for product in self.products:
        total += product.calculate_final_price(
            discount,
            coupon,
            premium_customer
        )

    return total


# ==================================================
# GUI
# ==================================================
class StoreGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Virtual Store System")
        self.root.geometry("750x550")

        self.cart = ShoppingCart()

        title = tk.Label(
            root,
            text="Virtual Store System",
            font=("Arial", 16, "bold")
        )
        title.pack(pady=10)

        # ------------------------
        # FORM
        # ------------------------
        form = tk.Frame(root)
        form.pack(pady=10)

        tk.Label(form, text="Product Name").grid(row=0, column=0, padx=5, pady=5)
        self.name_entry = tk.Entry(form, width=25)
        self.name_entry.grid(row=0, column=1)

        tk.Label(form, text="Price").grid(row=1, column=0, padx=5, pady=5)
        self.price_entry = tk.Entry(form, width=25)
        self.price_entry.grid(row=1, column=1)

        tk.Label(form, text="Stock").grid(row=2, column=0, padx=5, pady=5)
        self.stock_entry = tk.Entry(form, width=25)
        self.stock_entry.grid(row=2, column=1)

        tk.Label(form, text="Product Type").grid(row=3, column=0, padx=5, pady=5)

        self.product_type = ttk.Combobox(
            form,
            values=["Electronic", "Food", "Clothing"],
            state="readonly",
            width=22
        )

        self.product_type.grid(row=3, column=1)
        self.product_type.current(0)

        tk.Button(
            root,
            text="Add Product",
            command=self.add_product
        ).pack(pady=10)

        # ------------------------
        # PRODUCTS LIST
        # ------------------------
        tk.Label(
            root,
            text="Products in Cart",
            font=("Arial", 12, "bold")
        ).pack()

        self.products_list = tk.Listbox(
            root,
            width=90,
            height=12
        )

        self.products_list.pack(pady=10)

        # ------------------------
        # TOTAL
        # ------------------------
        tk.Button(
            root,
            text="Calculate Total",
            command=self.calculate_total
        ).pack(pady=10)

        self.total_label = tk.Label(
            root,
            text="Total Purchase: $0.00",
            font=("Arial", 12, "bold")
        )

        self.total_label.pack(pady=10)

    # ======================================
    # ADD PRODUCT
    # ======================================
    def add_product(self):

        try:
            name = self.name_entry.get().strip()
            price = float(self.price_entry.get())
            stock = int(self.stock_entry.get())
            product_type = self.product_type.get()

            if not name:
                messagebox.showerror(
                    "Error",
                    "Please enter a product name."
                )
                return

            if product_type == "Electronic":
                product = ElectronicProduct(name, price, stock)

            elif product_type == "Food":
                product = FoodProduct(name, price, stock)

            else:
                product = ClothingProduct(name, price, stock)

            self.cart.add_product(product)

            self.products_list.insert(
                tk.END,
                product.description()
            )

            self.name_entry.delete(0, tk.END)
            self.price_entry.delete(0, tk.END)
            self.stock_entry.delete(0, tk.END)

            messagebox.showinfo(
                "Success",
                "Product added successfully."
            )

        except ValueError:
            messagebox.showerror(
                "Error",
                "Price and Stock must be numeric values."
            )

    # ======================================
    # CALCULATE TOTAL
    # ======================================
    def calculate_total(self):

        total = self.cart.get_total()

        self.total_label.config(
            text=f"Total Purchase: ${total:.2f}"
        )

        messagebox.showinfo(
            "Total",
            f"Total Purchase: ${total:.2f}"
        )


# ==================================================
# MAIN
# ==================================================
root = tk.Tk()
app = StoreGUI(root)
root.mainloop()
