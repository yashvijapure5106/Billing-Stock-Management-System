from tkinter import *
from tkinter import ttk, messagebox
from db import connect_db

class DeleteCustomer(Frame):

    def __init__(self,parent,controller):
        Frame.__init__(self,parent)
        self.configure(bg="#eef2f7")

        Label(self,text="Delete Customer",
              font=("Segoe UI",22,"bold"),
              bg="#eef2f7").pack(pady=20)

        # Table
        self.table = ttk.Treeview(self,
            columns=("ID","Name","Phone","Address"),
            show="headings")

        self.table.heading("ID",text="ID")
        self.table.heading("Name",text="Name")
        self.table.heading("Phone",text="Phone")
        self.table.heading("Address",text="Address")

        self.table.column("ID",width=50,anchor=CENTER)
        self.table.column("Name",width=150)
        self.table.column("Phone",width=120,anchor=CENTER)
        self.table.column("Address",width=200)

        self.table.pack(fill=BOTH,expand=True,padx=20,pady=10)

        # Buttons
        Button(self,text="Load",
               command=self.load_data,
               bg="#1f2937",fg="white",width=15).pack(pady=5)

        Button(self,text="Delete",
               command=self.delete_customer,
               bg="#dc2626",fg="white",width=15).pack(pady=5)

        Button(self,text="Back",
               command=lambda: controller.show_frame("Dashboard"),
               bg="#6b7280",fg="white",width=12).pack(pady=5)

    # -------- LOAD --------
    def load_data(self):

        self.table.delete(*self.table.get_children())

        db = connect_db()
        cur = db.cursor()

        cur.execute("SELECT name,phone,address FROM customers")
        data = cur.fetchall()

        # 🔥 Sequential ID (UI only)
        for i,row in enumerate(data,start=1):
            self.table.insert("",END,
            values=(i,row[0],row[1],row[2]))

    # -------- DELETE --------
    def delete_customer(self):

        selected = self.table.selection()

        if not selected:
            messagebox.showerror("Error","Select a customer")
            return

        item = self.table.item(selected)
        phone = item["values"][2]   # phone column

        db = connect_db()
        cur = db.cursor()

        cur.execute("DELETE FROM customers WHERE phone=%s",(phone,))
        db.commit()

        messagebox.showinfo("Success","Customer Deleted")

        # reload (ID auto adjust hoil)
        self.load_data()