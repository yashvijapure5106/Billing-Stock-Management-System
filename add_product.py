from tkinter import *
from tkinter import messagebox
from db import connect_db

class AddProduct(Frame):

    def __init__(self,parent,controller):
        Frame.__init__(self,parent)
        self.configure(bg="#eef2f7")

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
        text="Add Product",
        font=("Segoe UI",22,"bold"),
        bg="#eef2f7",
        fg="#111827").pack(pady=25)

        # Card form
        form = Frame(self,
                     bg="#f9fafb",
                     padx=25,
                     pady=20,
                     bd=1,
                     relief="solid")

        form.pack(pady=10)

        # Product Name
        Label(form,
        text="Product Name",
        font=("Segoe UI",12),
        bg="#f9fafb").grid(row=0,column=0,sticky=W,pady=8)

        self.name = Entry(form,
        font=("Segoe UI",12),
        bd=2,
        relief=GROOVE,
        width=30)

        self.name.grid(row=0,column=1,pady=8)

        # Price
        Label(form,
        text="Price",
        font=("Segoe UI",12),
        bg="#f9fafb").grid(row=1,column=0,sticky=W,pady=8)

        self.price = Entry(form,
        font=("Segoe UI",12),
        bd=2,
        relief=GROOVE,
        width=30)

        self.price.grid(row=1,column=1,pady=8)

        # Stock
        Label(form,
        text="Stock",
        font=("Segoe UI",12),
        bg="#f9fafb").grid(row=2,column=0,sticky=W,pady=8)

        self.stock = Entry(form,
        font=("Segoe UI",12),
        bd=2,
        relief=GROOVE,
        width=30)

        self.stock.grid(row=2,column=1,pady=8)

        # Buttons
        btn_frame = Frame(self, bg="#eef2f7")
        btn_frame.pack(pady=20)

        Button(btn_frame,
        text="Save",
        command=self.save,
        **btn_primary).pack(side=LEFT,padx=10)

        Button(btn_frame,
        text="Back",
        command=lambda: controller.show_frame("Dashboard"),
        **btn_secondary).pack(side=LEFT,padx=10)


    def save(self):

        if not self.name.get() or not self.price.get() or not self.stock.get():
            messagebox.showerror("Error","All fields are required!")
            return

        if not self.price.get().isdigit() or not self.stock.get().isdigit():
            messagebox.showerror("Error","Price and Stock must be numeric")
            return

        db=connect_db()
        cur=db.cursor()

        cur.execute(
            "INSERT INTO products(name,price,stock) VALUES(%s,%s,%s)",
            (self.name.get(),self.price.get(),self.stock.get())
        )
        db.commit()

        messagebox.showinfo("Success","Product Added Successfully")

        self.name.delete(0,END)
        self.price.delete(0,END)
        self.stock.delete(0,END)