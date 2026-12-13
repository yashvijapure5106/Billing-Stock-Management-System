from tkinter import *
from tkinter import ttk
from db import connect_db

class BillHistory(Frame):

    def __init__(self,parent,controller):

        Frame.__init__(self,parent)
        self.configure(bg="#eef2f7")

        main=Frame(self,bg="white",padx=30,pady=30,bd=1,relief="solid")
        main.place(relx=0.5,rely=0.5,anchor=CENTER)

        Label(main,text="Bill History",
        font=("Segoe UI",18,"bold"),
        bg="white").pack(pady=10)

        self.table=ttk.Treeview(main)

        self.table["columns"]=("id","customer","product","qty","total","date")

        self.table.heading("#0",text="")
        self.table.heading("id",text="ID")
        self.table.heading("customer",text="Customer")
        self.table.heading("product",text="Product")
        self.table.heading("qty",text="Qty")
        self.table.heading("total",text="Total")
        self.table.heading("date",text="Date")

        self.table.column("#0",width=0,stretch=NO)

        self.table.pack(pady=15)

        Button(main,text="Load Bills",
        bg="#2563eb",fg="white",
        font=("Segoe UI",10,"bold"),
        width=15,command=self.load).pack(pady=5)

        Button(main,text="Back",
        bg="#374151",fg="white",
        font=("Segoe UI",10),
        width=15,
        command=lambda: controller.show_frame("Dashboard")).pack(pady=5)


    def load(self):

        db=connect_db()
        cur=db.cursor()

        self.table.delete(*self.table.get_children())

        cur.execute(
        "SELECT id,customer,product,qty,total,bill_date FROM bills"
        )

        for row in cur.fetchall():

            self.table.insert("",END,values=row)