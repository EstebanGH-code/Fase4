# ==========================================================
# UNIVERSIDAD
# Sistema de Tienda Virtual
# Participantes:
# - Kevin Treco
# - _______________________
# - _______________________
# ==========================================================

import tkinter as tk
from tkinter import ttk, messagebox
from abc import ABC, abstractmethod
import logging

# ==========================================================
# CONFIGURACIÓN DE LOGS
# ==========================================================

logging.basicConfig(
    filename="store.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ==========================================================
# CLASE ABSTRACTA PRODUCTO
# ==========================================================

class Product(ABC):

    def __init__(self, name, price, stock):

        self.__name = name
        self.__price = price
        self.__stock = stock

    # ===========================
    # ENCAPSULAMIENTO
    # ===========================

    @property
    def name(self):
        return self.__name

    @property
    def price(self):
        return self.__price

    @property
    def stock(self):
        return self.__stock

    @stock.setter
    def stock(self, value):

        if value >= 0:
            self.__stock = value

    # ===========================
    # MÉTODOS ABSTRACTOS
    # ===========================

    @abstractmethod
    def description(self):
        pass

    @abstractmethod
    def calculate_discount(
        self,
        discount,
        coupon=0,
        premium_customer=False
    ):
        pass

    # ===========================
    # PRECIO FINAL
    # ===========================

    def calculate_final_price(

        self,
        discount=0,
        coupon=0,
        premium_customer=False

    ):

        discount_amount = self.calculate_discount(
            discount,
            coupon,
            premium_customer
        )

        final_price = self.price - discount_amount

        if final_price < 0:
            final_price = 0

        return final_price
        # ==========================================================
# PRODUCTO ELECTRÓNICO
# ==========================================================

class ElectronicProduct(Product):

    def description(self):

        return (
            f"Electronic Product\n"
            f"Name: {self.name}\n"
            f"Price: ${self.price:.2f}\n"
            f"Stock: {self.stock}"
        )

    def calculate_discount(
        self,
        discount,
        coupon=0,
        premium_customer=False
    ):

        total_discount = discount + coupon + 10

        if premium_customer:
            total_discount += 5

        if total_discount > 100:
            total_discount = 100

        return self.price * (total_discount / 100)


# ==========================================================
# PRODUCTO ALIMENTO
# ==========================================================

class FoodProduct(Product):

    def description(self):

        return (
            f"Food Product\n"
            f"Name: {self.name}\n"
            f"Price: ${self.price:.2f}\n"
            f"Stock: {self.stock}"
        )

    def calculate_discount(
        self,
        discount,
        coupon=0,
        premium_customer=False
    ):

        total_discount = discount + coupon

        if premium_customer:
            total_discount += 5

        # Máximo permitido del 20%
        if total_discount > 20:
            total_discount = 20

        return self.price * (total_discount / 100)


# ==========================================================
# PRODUCTO ROPA
# ==========================================================

class ClothingProduct(Product):

    def description(self):

        return (
            f"Clothing Product\n"
            f"Name: {self.name}\n"
            f"Price: ${self.price:.2f}\n"
            f"Stock: {self.stock}"
        )

    def calculate_discount(
        self,
        discount,
        coupon=0,
        premium_customer=False
    ):

        total_discount = discount + coupon

        if premium_customer:
            total_discount += 10

        if total_discount > 100:
            total_discount = 100

        return self.price * (total_discount / 100)
        # ==========================================================
# CARRITO DE COMPRAS
# ==========================================================

class ShoppingCart:

    def __init__(self):

        self.products = []

    # ======================================
    # AGREGAR PRODUCTO
    # ======================================

    def add_product(self, product):

        self.products.append(product)

        logging.info(
            f"Product added: {product.name}"
        )

    # ======================================
    # MOSTRAR PRODUCTOS (POLIMORFISMO)
    # ======================================

    def show_products(self):

        descriptions = []

        for product in self.products:

            # Cada objeto ejecuta su propia descripción
            descriptions.append(
                product.description()
            )

        return descriptions

    # ======================================
    # CALCULAR TOTAL (POLIMORFISMO)
    # ======================================

    def get_total(

        self,
        discount=0,
        coupon=0,
        premium_customer=False

    ):

        subtotal = 0
        total_discount = 0
        total = 0

        for product in self.products:

            subtotal += product.price

            discount_amount = product.calculate_discount(
                discount,
                coupon,
                premium_customer
            )

            total_discount += discount_amount

            total += product.calculate_final_price(
                discount,
                coupon,
                premium_customer
            )

            logging.info(
                f"{product.name} | "
                f"Original: ${product.price:.2f} | "
                f"Discount: ${discount_amount:.2f} | "
                f"Final: ${product.calculate_final_price(discount,coupon,premium_customer):.2f}"
            )

        logging.info(
            f"Purchase Total: ${total:.2f}"
        )

        return subtotal, total_discount, total
        # ==========================================================
# INTERFAZ GRÁFICA
# ==========================================================

class StoreGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Virtual Store System")
        self.root.geometry("850x700")

        self.cart = ShoppingCart()

        title = tk.Label(
            root,
            text="Virtual Store System",
            font=("Arial", 18, "bold")
        )

        title.pack(pady=10)

        # =====================================
        # FORMULARIO
        # =====================================

        form = tk.Frame(root)
        form.pack(pady=10)

        tk.Label(
            form,
            text="Product Name"
        ).grid(row=0, column=0, padx=5, pady=5)

        self.name_entry = tk.Entry(
            form,
            width=25
        )

        self.name_entry.grid(row=0, column=1)

        tk.Label(
            form,
            text="Price"
        ).grid(row=1, column=0)

        self.price_entry = tk.Entry(
            form,
            width=25
        )

        self.price_entry.grid(row=1, column=1)

        tk.Label(
            form,
            text="Stock"
        ).grid(row=2, column=0)

        self.stock_entry = tk.Entry(
            form,
            width=25
        )

        self.stock_entry.grid(row=2, column=1)

        tk.Label(
            form,
            text="Product Type"
        ).grid(row=3, column=0)

        self.product_type = ttk.Combobox(
            form,
            values=[
                "Electronic",
                "Food",
                "Clothing"
            ],
            state="readonly",
            width=22
        )

        self.product_type.grid(row=3, column=1)
        self.product_type.current(0)

        # =====================================
        # DESCUENTOS
        # =====================================

        tk.Label(
            form,
            text="Base Discount (%)"
        ).grid(row=4, column=0)

        self.discount_entry = tk.Entry(
            form,
            width=25
        )

        self.discount_entry.insert(0, "0")
        self.discount_entry.grid(row=4, column=1)

        tk.Label(
            form,
            text="Coupon (%)"
        ).grid(row=5, column=0)

        self.coupon_entry = tk.Entry(
            form,
            width=25
        )

        self.coupon_entry.insert(0, "0")
        self.coupon_entry.grid(row=5, column=1)

        self.premium_var = tk.BooleanVar()

        tk.Checkbutton(
            form,
            text="Premium Customer",
            variable=self.premium_var
        ).grid(
            row=6,
            columnspan=2,
            pady=5
        )

        # =====================================
        # BOTONES
        # =====================================

        tk.Button(
            root,
            text="Add Product",
            width=20,
            command=self.add_product
        ).pack(pady=5)

        tk.Button(
            root,
            text="Calculate Total",
            width=20,
            command=self.calculate_total
        ).pack(pady=5)

        # =====================================
        # LISTA
        # =====================================

        tk.Label(
            root,
            text="Products",
            font=("Arial",12,"bold")
        ).pack()

        self.products_list = tk.Listbox(
            root,
            width=100,
            height=12
        )

        self.products_list.pack(pady=10)

        # =====================================
        # RESULTADOS
        # =====================================

        self.total_label = tk.Label(
            root,
            text="Subtotal: $0.00\nDiscount: $0.00\nTotal: $0.00",
            font=("Arial",12,"bold")
        )

        self.total_label.pack(pady=10)
            # ==========================================================
    # AGREGAR PRODUCTO
    # ==========================================================

    def add_product(self):

        try:

            name = self.name_entry.get().strip()
            price = float(self.price_entry.get())
            stock = int(self.stock_entry.get())
            product_type = self.product_type.get()

            if not name:
                raise ValueError("Product name cannot be empty.")

            if price <= 0:
                raise ValueError("Price must be greater than zero.")

            if stock < 0:
                raise ValueError("Stock cannot be negative.")

            if product_type == "Electronic":

                product = ElectronicProduct(
                    name,
                    price,
                    stock
                )

            elif product_type == "Food":

                product = FoodProduct(
                    name,
                    price,
                    stock
                )

            else:

                product = ClothingProduct(
                    name,
                    price,
                    stock
                )

            self.cart.add_product(product)

            self.products_list.insert(
                tk.END,
                product.description()
            )

            logging.info(
                f"Product Added -> {product.name}"
            )

            self.name_entry.delete(0, tk.END)
            self.price_entry.delete(0, tk.END)
            self.stock_entry.delete(0, tk.END)

            messagebox.showinfo(
                "Success",
                "Product added successfully."
            )

        except ValueError as error:

            logging.error(str(error))

            messagebox.showerror(
                "Validation Error",
                str(error)
            )

        except Exception as error:

            logging.exception(error)

            messagebox.showerror(
                "System Error",
                "Unexpected error."
            )


    # ==========================================================
    # CALCULAR TOTAL
    # ==========================================================

    def calculate_total(self):

        try:

            discount = float(
                self.discount_entry.get()
            )

            coupon = float(
                self.coupon_entry.get()
            )

            premium = self.premium_var.get()

            subtotal, total_discount, total = self.cart.get_total(

                discount,
                coupon,
                premium

            )

            self.total_label.config(

                text=
                f"Subtotal: ${subtotal:.2f}\n"
                f"Discount: ${total_discount:.2f}\n"
                f"Total: ${total:.2f}"

            )

            logging.info(

                f"Subtotal: {subtotal} | "
                f"Discount: {total_discount} | "
                f"Total: {total}"

            )

            messagebox.showinfo(

                "Purchase Summary",

                f"Subtotal: ${subtotal:.2f}\n\n"
                f"Discount: ${total_discount:.2f}\n\n"
                f"Total: ${total:.2f}"

            )

        except ValueError:

            logging.error(
                "Invalid values entered."
            )

            messagebox.showerror(

                "Error",

                "Discount and Coupon must be numeric."

            )

        except Exception as error:

            logging.exception(error)

            messagebox.showerror(

                "System Error",

                "Unexpected error."

            )
if __name__ == "__main__":
    root = tk.Tk()
    app = StoreGUI(root)
    root.mainloop()
 
 #GRACIAS ATT KEVIN TRECO  
 
