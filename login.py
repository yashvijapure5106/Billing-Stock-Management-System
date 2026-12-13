from tkinter import *
from tkinter import messagebox

class LoginPage(Frame):

    def __init__(self, parent, controller):

        Frame.__init__(self, parent)
        self.controller = controller
        self.configure(bg="#eef2f7")

        self.pack_propagate(False)

        container = Frame(self, bg="#eef2f7")
        container.place(relx=0.5, rely=0.5, anchor="center")

        box = Frame(container, bg="white", padx=40, pady=40, bd=1, relief="solid")
        box.pack()

        Label(
            box,
            text="Padmini Billing System",
            font=("Segoe UI",18,"bold"),
            bg="white",
            fg="#1f2937"
        ).pack(pady=10)

        Label(
            box,
            text="Admin Login",
            font=("Segoe UI",12),
            bg="white"
        ).pack(pady=5)

        # -------- Username --------
        Label(box,text="Username",font=("Segoe UI",11),bg="white").pack(pady=5)

        self.user = Entry(box,font=("Segoe UI",11),width=28)
        self.user.pack(pady=5)

        # -------- Password --------
        Label(box,text="Password",font=("Segoe UI",11),bg="white").pack(pady=5)

        self.pwd = Entry(box,show="*",font=("Segoe UI",11),width=28)
        self.pwd.pack(pady=5)

        # -------- Button --------
        Button(
            box,
            text="Login",
            bg="#1f2937",
            fg="white",
            font=("Segoe UI",10,"bold"),
            width=18,
            command=self.login
        ).pack(pady=20)

    # 🔥 LOGIN FUNCTION
    def login(self):

        username = self.user.get().strip()
        password = self.pwd.get().strip()

        # -------- Empty Check --------
        if not username or not password:
            messagebox.showerror("Error","Enter Username and Password")
            return

        # 🔥 HARDCODED LOGIN (simple project)
        if username == "admin" and password == "1234":
            messagebox.showinfo("Success","Login Successful")
            self.controller.show_frame("Dashboard")
        else:
            messagebox.showerror("Error","Invalid Username or Password")

            # clear fields
            self.user.delete(0,END)
            self.pwd.delete(0,END)