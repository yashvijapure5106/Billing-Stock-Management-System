from tkinter import *
import tempfile
import os
from datetime import datetime

class InvoicePage(Frame):

    def __init__(self,parent,controller):

        Frame.__init__(self,parent)
        self.controller = controller

        Label(self,text="PADMINI DISTRIBUTORS",
              font=("Arial",20,"bold")).pack(pady=5)

        Label(self,text="Battery Shop Billing System",
              font=("Arial",11)).pack()

        self.details = Label(self,font=("Courier",12),justify=LEFT)
        self.details.pack(pady=20)

        Button(self,text="Print Bill",
               command=self.print_bill,
               bg="green",fg="white",width=15).pack(pady=5)

        Button(self,text="Back",
               command=lambda: controller.show_frame("Dashboard"),
               width=12).pack(pady=5)

        self.bill_text = ""


    def load_invoice(self,data):

        # current date & time
        now = datetime.now().strftime("%d-%m-%Y  %H:%M:%S")

        self.bill_text = f"""
==================================
        PADMINI DISTRIBUTORS
==================================

Bill No : {data.get('billno','N/A')}
Date    : {now}

Customer : {data.get('customer','')}
Phone    : {data.get('phone','')}
Address  : {data.get('address','')}

----------------------------------
Product  : {data.get('product','')}
Price    : {data.get('price','')}
Qty      : {data.get('qty','')}

----------------------------------
Total    : {data.get('total','')}
==================================

        Thank You Visit Again
"""

        self.details.config(text=self.bill_text)


    def print_bill(self):

        file = tempfile.mktemp(".txt")

        with open(file,"w") as f:
            f.write(self.bill_text)

        os.startfile(file,"print")