from tkinter import *
from tkinter import ttk
from db import connect_db

class ViewProducts(Frame):

    def __init__(self,parent,controller):
        Frame.__init__(self,parent)
        self.configure(bg="#eef2f7")

        btn_primary = {
            "font": ("Segoe UI",12,"bold"),
            "width": 18,
            "bg": "#1f2937",
            "fg": "white",
            "bd": 0
        }

        btn_secondary = {
            "font": ("Segoe UI",11),
            "width": 14,
            "bg": "#6b7280",
            "fg": "white",
            "bd": 0
        }

        Label(self,text="View Products",
        font=("Segoe UI",22,"bold"),
        bg="#eef2f7").pack(pady=20)

        style = ttk.Style()
        style.theme_use("clam")

        style.configure("Treeview",font=("Segoe UI",11),rowheight=30)
        style.configure("Treeview.Heading",font=("Segoe UI",12,"bold"))

        table_frame = Frame(self,bg="#eef2f7")
        table_frame.pack(padx=20,pady=10,fill=BOTH,expand=True)

        self.table = ttk.Treeview(table_frame,
        columns=("No","Name","Price","Stock"),
        show="headings")

        self.table.heading("No",text="No")
        self.table.heading("Name",text="Product Name")
        self.table.heading("Price",text="Price")
        self.table.heading("Stock",text="Stock")

        self.table.column("No",width=50,anchor=CENTER)
        self.table.column("Name",width=180)
        self.table.column("Price",width=100,anchor=CENTER)
        self.table.column("Stock",width=100,anchor=CENTER)

        self.table.pack(fill=BOTH,expand=True)

        btn_frame = Frame(self,bg="#eef2f7")
        btn_frame.pack(pady=10)

        Button(btn_frame,text="Load",
        command=self.load_data,
        **btn_primary).pack(side=LEFT,padx=10)

        Button(self,text="Back",
        command=lambda: controller.show_frame("Dashboard"),
        **btn_secondary).pack(pady=5)


    def load_data(self):

        for row in self.table.get_children():
            self.table.delete(row)

        db=connect_db()
        cur=db.cursor()

        cur.execute("SELECT * FROM products")
        data=cur.fetchall()

        for i,row in enumerate(data,start=1):
            self.table.insert("",END,
            values=(i,row[1],row[2],row[3]))