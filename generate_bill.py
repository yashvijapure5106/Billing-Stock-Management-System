from tkinter import *
from tkinter import ttk, messagebox
from db import connect_db

class GenerateBill(Frame):

    def __init__(self, parent, controller):
        Frame.__init__(self, parent)
        self.controller = controller
        self.configure(bg="#eef2f7")
        self.stock = 0

        # Button styles
        btn_primary = {
            "font": ("Segoe UI",12,"bold"),
            "width": 18,
            "bg": "#1f2937",
            "fg": "white",
            "bd": 0,
            "activebackground": "#374151",
            "cursor": "hand2"
        }

        btn_secondary = {
            "font": ("Segoe UI",11),
            "width": 14,
            "bg": "#6b7280",
            "fg": "white",
            "bd": 0,
            "cursor": "hand2"
        }

        # Title
        Label(self,
        text="Generate Bill",
        font=("Segoe UI",22,"bold"),
        bg="#eef2f7",
        fg="#111827").pack(pady=25)

        container = Frame(self, bg="#eef2f7")
        container.pack(pady=10, padx=20)

        # -------- Customer --------
        frame_cust = Frame(container, bg="#f9fafb", padx=20, pady=15, bd=1, relief="solid")
        frame_cust.grid(row=0, column=0, pady=10)

        Label(frame_cust, text="Customer", font=("Segoe UI",12), bg="#f9fafb").grid(row=0,column=0,sticky=W,pady=5)
        self.customer = ttk.Combobox(frame_cust, width=28, state="readonly", font=("Segoe UI",11))
        self.customer.grid(row=0,column=1,pady=5)
        self.customer.bind("<<ComboboxSelected>>", self.customer_data)

        Label(frame_cust, text="Phone", font=("Segoe UI",12), bg="#f9fafb").grid(row=1,column=0,sticky=W,pady=5)
        self.phone = Entry(frame_cust, font=("Segoe UI",11), width=30)
        self.phone.grid(row=1,column=1,pady=5)

        Label(frame_cust, text="Address", font=("Segoe UI",12), bg="#f9fafb").grid(row=2,column=0,sticky=W,pady=5)
        self.address = Entry(frame_cust, font=("Segoe UI",11), width=30)
        self.address.grid(row=2,column=1,pady=5)

        # -------- Product --------
        frame_prod = Frame(container, bg="#f9fafb", padx=20, pady=15, bd=1, relief="solid")
        frame_prod.grid(row=1, column=0, pady=10)

        Label(frame_prod, text="Product", font=("Segoe UI",12), bg="#f9fafb").grid(row=0,column=0,sticky=W,pady=5)
        self.product = ttk.Combobox(frame_prod, width=28, state="readonly", font=("Segoe UI",11))
        self.product.grid(row=0,column=1,pady=5)
        self.product.bind("<<ComboboxSelected>>", self.product_data)

        Label(frame_prod, text="Price", font=("Segoe UI",12), bg="#f9fafb").grid(row=1,column=0,sticky=W,pady=5)
        self.price = Entry(frame_prod, font=("Segoe UI",11), width=30)
        self.price.grid(row=1,column=1,pady=5)

        Label(frame_prod, text="Quantity", font=("Segoe UI",12), bg="#f9fafb").grid(row=2,column=0,sticky=W,pady=5)
        self.qty = Entry(frame_prod, font=("Segoe UI",11), width=30)
        self.qty.grid(row=2,column=1,pady=5)

        # -------- Buttons --------
        btn_frame = Frame(container, bg="#eef2f7")
        btn_frame.grid(row=2,column=0, pady=20)

        Button(btn_frame,
        text="Generate Bill",
        command=self.generate_bill,
        **btn_primary).pack(side=LEFT, padx=10)

        Button(btn_frame,
        text="Back",
        command=lambda: controller.show_frame("Dashboard"),
        **btn_secondary).pack(side=LEFT, padx=10)

        self.load_dropdown()

    def tkraise(self,*args,**kwargs):
        self.load_dropdown()
        super().tkraise(*args, **kwargs)

    # -------- Load dropdown --------
    def load_dropdown(self):
        db = connect_db()
        cur = db.cursor()

        cur.execute("SELECT name FROM customers")
        self.customer["values"] = [i[0] for i in cur.fetchall()]

        cur.execute("SELECT name FROM products")
        self.product["values"] = [i[0] for i in cur.fetchall()]

        # reset
        self.customer.set("")
        self.product.set("")
        self.phone.delete(0,END)
        self.address.delete(0,END)
        self.price.delete(0,END)
        self.qty.delete(0,END)
        self.stock = 0

    def customer_data(self,event):
        db = connect_db()
        cur = db.cursor()

        cur.execute("SELECT phone,address FROM customers WHERE name=%s",(self.customer.get(),))
        data = cur.fetchone()

        if data:
            self.phone.delete(0,END)
            self.phone.insert(0,data[0])
            self.address.delete(0,END)
            self.address.insert(0,data[1])

    def product_data(self,event):
        db = connect_db()
        cur = db.cursor()

        cur.execute("SELECT price,stock FROM products WHERE name=%s",(self.product.get(),))
        data = cur.fetchone()

        if data:
            self.price.delete(0,END)
            self.price.insert(0,data[0])
            self.stock = data[1]

    def generate_bill(self):

        if not self.customer.get() or not self.product.get() or not self.qty.get():
            messagebox.showerror("Error","All fields required!")
            return

        try:
            qty = int(self.qty.get())
            price = float(self.price.get())
        except:
            messagebox.showerror("Error","Invalid input")
            return

        if qty <= 0:
            messagebox.showerror("Error","Quantity must be > 0")
            return

        if qty > self.stock:
            messagebox.showerror("Error","Not enough stock")
            return

        total = qty * price

        db = connect_db()
        cur = db.cursor()

        # SAVE BILL
        cur.execute(
            "INSERT INTO bills(customer,product,qty,total,bill_date) VALUES(%s,%s,%s,%s,NOW())",
            (self.customer.get(), self.product.get(), qty, total)
        )
        db.commit()

        # BILL NUMBER
        cur.execute("SELECT MAX(id) FROM bills")
        bill_no = cur.fetchone()[0]

        # UPDATE STOCK
        cur.execute(
            "UPDATE products SET stock=%s WHERE name=%s",
            (self.stock - qty, self.product.get())
        )
        db.commit()

        data = {
            "billno": bill_no,
            "customer": self.customer.get(),
            "phone": self.phone.get(),
            "address": self.address.get(),
            "product": self.product.get(),
            "price": price,
            "qty": qty,
            "total": total
        }

        invoice = self.controller.frames["InvoicePage"]
        invoice.load_invoice(data)
        self.controller.show_frame("InvoicePage")

        self.qty.delete(0,END)