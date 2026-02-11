import tkinter as tk
from tkinter import messagebox
from data_store import users
from screens.admin_home import AdminHome
from screens.user_home import UserHome

class LoginScreen(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.pack()

        tk.Label(self, text="Login", font=("Arial", 18)).pack(pady=10)

        tk.Label(self, text="Username").pack()
        self.username = tk.Entry(self)
        self.username.pack()

        tk.Label(self, text="Password").pack()
        self.password = tk.Entry(self, show="*")
        self.password.pack()

        tk.Button(self, text="Login", command=self.login).pack(pady=10)

    def login(self):
        uname = self.username.get()
        pwd = self.password.get()

        for user in users:
            if user["username"] == uname and user["password"] == pwd:
                self.master.current_user = user
                self.destroy()

                if user["role"] == "admin":
                    AdminHome(self.master)
                else:
                    UserHome(self.master)
                return

        messagebox.showerror("Error", "Invalid Credentials")
