import tkinter as tk
from tkinter import ttk, messagebox

class Product:
    def __init__(self,name,price,stock):
        self.__name=name
        self.__price=price
        self.__stock=stock

    @property
    def name(self): return self.__name
    @property
    def price(self): return self.__price
    @property
    def stock(self): return self.__stock

    def description(self):
        return f"{self.name} - ${self.price:.2f}"

    def calculate_discount(self,discount,coupon=0,premium_customer=False):
        total=discount+coupon+(5 if premium_customer else 0)
        return self.price*(total/100)

    def calculate_final_price(self,discount=0,coupon=0,premium_customer=False):
        return self.price-self.calculate_discount(discount,coupon,premium_customer)

class ElectronicProduct(Product):
    def description(self): return f"Electronic: {self.name} | ${self.price:.2f}"
    def calculate_discount(self,discount,coupon=0,premium_customer=False):
        total=discount+coupon+10+(5 if premium_customer else 0)
        return self.price*(total/100)

class FoodProduct(Product):
    def description(self): return f"Food: {self.name} | ${self.price:.2f}"
    def calculate_discount(self,discount,coupon=0,premium_customer=False):
        total=discount+coupon+(5 if premium_customer else 0)
        total=min(total,20)
        return self.price*(total/100)

class ClothingProduct(Product):
    def description(self): return f"Clothing: {self.name} | ${self.price:.2f}"
    def calculate_discount(self,discount,coupon=0,premium_customer=False):
        total=discount+coupon+(10 if premium_customer else 0)
        return self.price*(total/100)

class ShoppingCart:
    def __init__(self): self.products=[]
    def add_product(self,p): self.products.append(p)
    def get_total(self,discount=0,coupon=0,premium_customer=False):
        subtotal=0; total=0
        for p in self.products:
            subtotal+=p.price
            total+=p.calculate_final_price(discount,coupon,premium_customer)
        return subtotal, subtotal-total, total

class StoreGUI:
    def __init__(self,root):
        self.root=root
        self.root.title("Virtual Store System")
        self.cart=ShoppingCart()
        f=tk.Frame(root); f.pack(padx=10,pady=10)
        labels=["Product Name","Price","Stock","Product Type","Base Discount (%)","Coupon (%)"]
        for i,l in enumerate(labels): tk.Label(f,text=l).grid(row=i,column=0,sticky="w")
        self.name=tk.Entry(f); self.name.grid(row=0,column=1)
        self.price=tk.Entry(f); self.price.grid(row=1,column=1)
        self.stock=tk.Entry(f); self.stock.grid(row=2,column=1)
        self.ptype=ttk.Combobox(f,values=["Electronic","Food","Clothing"],state="readonly"); self.ptype.current(0); self.ptype.grid(row=3,column=1)
        self.dis=tk.Entry(f); self.dis.insert(0,"0"); self.dis.grid(row=4,column=1)
        self.cup=tk.Entry(f); self.cup.insert(0,"0"); self.cup.grid(row=5,column=1)
        self.prem=tk.BooleanVar()
        tk.Checkbutton(f,text="Premium Customer",variable=self.prem).grid(row=6,columnspan=2,sticky="w")
        tk.Button(root,text="Add Product",command=self.add).pack()
        self.list=tk.Listbox(root,width=80); self.list.pack()
        tk.Button(root,text="Calculate Total",command=self.total).pack()
        self.lbl=tk.Label(root,text="Total: $0.00"); self.lbl.pack()

    def add(self):
        try:
            n=self.name.get().strip(); p=float(self.price.get()); s=int(self.stock.get())
            if not n or p<0 or s<0: raise ValueError
            t=self.ptype.get()
            prod={"Electronic":ElectronicProduct,"Food":FoodProduct}.get(t,ClothingProduct)(n,p,s)
            self.cart.add_product(prod)
            self.list.insert(tk.END,prod.description())
            self.name.delete(0,tk.END); self.price.delete(0,tk.END); self.stock.delete(0,tk.END)
        except:
            messagebox.showerror("Error","Verify entered data.")

    def total(self):
        try:
            d=float(self.dis.get()); c=float(self.cup.get()); pr=self.prem.get()
            sub,desc,tot=self.cart.get_total(d,c,pr)
            self.lbl.config(text=f"Subtotal: ${sub:.2f} | Discount: ${desc:.2f} | Total: ${tot:.2f}")
            messagebox.showinfo("Purchase",f"Subtotal: ${sub:.2f}\nDiscount: ${desc:.2f}\nTotal: ${tot:.2f}")
        except:
            messagebox.showerror("Error","Invalid discount values.")

root=tk.Tk()
StoreGUI(root)
root.mainloop()
