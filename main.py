from tkinter import *
from tkinter import ttk
from login import LoginPage
from dashboard import Dashboard
from add_customer import AddCustomer
from view_customers import ViewCustomers
from delete_customer import DeleteCustomer
from add_product import AddProduct
from view_products import ViewProducts
from delete_product import DeleteProduct
from generate_bill import GenerateBill
from bill_history import BillHistory
from invoice_page import InvoicePage

class App(Tk):

    def __init__(self):
        super().__init__()

        self.title("Padmini Billing System")
        self.configure(bg="#eef2f7")
        self.state('zoomed')  # maximize on Windows

        style = ttk.Style()
        style.theme_use("clam")

        container = Frame(self)
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        # Load all frames
        self.frames = {}
        for F in (LoginPage, Dashboard, AddCustomer, ViewCustomers, DeleteCustomer,
                  AddProduct, ViewProducts, DeleteProduct, GenerateBill, BillHistory, InvoicePage):
            frame = F(container, self)
            self.frames[F.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("LoginPage")

    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()

if __name__ == "__main__":
    app = App()
    app.mainloop()