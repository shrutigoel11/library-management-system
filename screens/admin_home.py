import tkinter as tk
from screens.maintenance import MaintenanceScreen
from screens.transactions import TransactionsScreen
from screens.reports import ReportsScreen


class AdminHome(tk.Frame):

    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.pack(fill="both", expand=True)

        tk.Label(self, text="Admin Home",
                 font=("Arial", 16)).pack(pady=20)

        tk.Button(self, text="Maintenance",
                  width=20,
                  command=self.open_maintenance).pack(pady=5)

        tk.Button(self, text="Transactions",
                  width=20,
                  command=self.open_transactions).pack(pady=5)

        tk.Button(self, text="Reports",
                  width=20,
                  command=self.open_reports).pack(pady=5)

        tk.Button(self, text="Logout",
                  width=20,
                  command=self.logout).pack(pady=20)

    # ==========================
    # NAVIGATION METHODS
    # ==========================

    def open_maintenance(self):
        self.destroy()
        MaintenanceScreen(self.master)

    def open_transactions(self):
        self.destroy()
        TransactionsScreen(self.master)

    def open_reports(self):
        self.destroy()
        ReportsScreen(self.master)

    def logout(self):
        self.master.current_user = None
        self.destroy()
        from screens.login_screen import LoginScreen

        LoginScreen(self.master)
