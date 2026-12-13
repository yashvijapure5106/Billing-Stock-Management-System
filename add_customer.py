from tkinter import *
from tkinter import messagebox
from db import connect_db

class AddCustomer(Frame):

    def __init__(self,parent,controller):
        Frame.__init__(self,parent)
        self.configure(bg="#eef2f7")

        Label(self,text="Add Customer",
              font=("Segoe UI",20,"bold"),
              bg="#eef2f7").pack(pady=20)

        # -------- Name --------
        Label(self,text="Name",bg="#eef2f7").pack()

        # 🔥 NAME VALIDATION ADD
        vcmd_name = (self.register(self.validate_name), '%P')

        self.name = Entry(self,
            font=("Segoe UI",12),
            validate="key",
            validatecommand=vcmd_name)
        self.name.pack(pady=5)

        # -------- Phone --------
        Label(self,text="Phone",bg="#eef2f7").pack()

        vcmd = (self.register(self.validate_phone), '%P')
        self.phone = Entry(self,
            font=("Segoe UI",12),
            validate="key",
            validatecommand=vcmd)
        self.phone.pack(pady=5)

        # -------- Address --------
        Label(self,text="Address",bg="#eef2f7").pack()
        self.address = Entry(self,font=("Segoe UI",12))
        self.address.pack(pady=5)

        Button(self,text="Save",
               command=self.save,
               bg="#1f2937",
               fg="white",
               font=("Segoe UI",11,"bold"),
               width=15).pack(pady=15)

        Button(self,text="Back",
               command=lambda: controller.show_frame("Dashboard"),
               bg="#6b7280",
               fg="white",
               font=("Segoe UI",10),
               width=12).pack(pady=5)

    # 🔥 NAME VALIDATION (SPACE + ALPHABETS)
    def validate_name(self,value):
        if value == "":
            return True
        return all(ch.isalpha() or ch == " " for ch in value)

    # -------- Phone Validation --------
    def validate_phone(self,value):
        if value.isdigit() and len(value) <= 10:
            return True
        elif value == "":
            return True
        else:
            return False

    def save(self):

        name = self.name.get().strip()
        phone = self.phone.get()
        address = self.address.get().strip()

        # check all fields filled
        if not name or not phone or not address:
            messagebox.showerror("Error","All fields are required!")
            return

        # 🔥 FINAL SAFETY CHECK
        if not name.replace(" ", "").isalpha():
            messagebox.showerror("Error","Only alphabets allowed in name")
            return

        # check phone length
        if len(phone) != 10:
            messagebox.showerror("Error","Phone number must be 10 digits")
            return

        db = connect_db()
        cur = db.cursor()

        try:
            cur.execute(
                "INSERT INTO customers(name,phone,address) VALUES(%s,%s,%s)",
                (name, phone, address)
            )
            db.commit()

            messagebox.showinfo("Success","Customer Added Successfully")

            self.name.delete(0,END)
            self.phone.delete(0,END)
            self.address.delete(0,END)

        except:
            messagebox.showerror("Error","Phone already exists")