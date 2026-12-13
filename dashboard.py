from tkinter import *

class Dashboard(Frame):

    def __init__(self, parent, controller):

        Frame.__init__(self, parent)
        self.configure(bg="#eef2f7")

        # ---------- TOP BAR ----------
        topbar = Frame(self, bg="#1f2937", height=60)
        topbar.pack(fill=X)

        Label(
            topbar,
            text="Padmini Billing System",
            bg="#1f2937",
            fg="white",
            font=("Segoe UI",18,"bold")
        ).pack(pady=12)


        # ---------- SIDEBAR ----------
        sidebar = Frame(self, bg="white", width=220)
        sidebar.pack(side=LEFT, fill=Y)

        Label(
            sidebar,
            text="MENU",
            bg="white",
            fg="#1f2937",
            font=("Segoe UI",14,"bold")
        ).pack(pady=20)


        # ---------- CONTENT ----------
        content = Frame(self, bg="#eef2f7")
        content.pack(side=RIGHT, expand=True, fill=BOTH)


        Label(
            content,
            text="Welcome",
            font=("Segoe UI",28,"bold"),
            bg="#eef2f7",
            fg="#1f2937"
        ).pack(pady=40)

        Label(
            content,
            text="Manage Customers, Products and Bills Easily",
            font=("Segoe UI",12),
            bg="#eef2f7",
            fg="#6b7280"
        ).pack()


        # ---------- CARD SECTION ----------
        cards = Frame(content, bg="#eef2f7")
        cards.pack(pady=40)

        def create_card(title):

            card = Frame(cards, bg="white", width=180, height=90, bd=1, relief="solid")
            card.pack(side=LEFT, padx=15)

            Label(
                card,
                text=title,
                bg="white",
                fg="#111827",
                font=("Segoe UI",12,"bold")
            ).place(relx=0.5, rely=0.5, anchor=CENTER)



        # ---------- MENU BUTTON ----------
        def menu_button(text, command):

            btn = Button(
                sidebar,
                text=text,
                command=command,
                font=("Segoe UI",11),
                bg="white",
                fg="#374151",
                bd=0,
                width=20,
                pady=10,
                anchor="w",
                cursor="hand2"
            )

            btn.pack(pady=3)

            btn.bind("<Enter>", lambda e: btn.config(bg="#f3f4f6"))
            btn.bind("<Leave>", lambda e: btn.config(bg="white"))


        menu_button("   Add Customer",
        lambda: controller.show_frame("AddCustomer"))

        menu_button("   View Customers",
        lambda: controller.show_frame("ViewCustomers"))

        menu_button("   Delete Customer",
        lambda: controller.show_frame("DeleteCustomer"))

        menu_button("   Add Product",
        lambda: controller.show_frame("AddProduct"))

        menu_button("   View Products",
        lambda: controller.show_frame("ViewProducts"))

        menu_button("   Delete Product",
        lambda: controller.show_frame("DeleteProduct"))

        menu_button("   Generate Bill",
        lambda: controller.show_frame("GenerateBill"))

        menu_button("   Bill History",
        lambda: controller.show_frame("BillHistory"))