import tkinter as tk
import datetime

from data_store import books, memberships, issued_books


class ReportsScreen(tk.Frame):

    def __init__(self, master):
        super().__init__(master)
        self.pack(fill="both", expand=True)

        tk.Label(self, text="Reports",
                 font=("Arial", 16)).pack(pady=10)

        tk.Button(self, text="Master List of Books",
                  command=self.books_report).pack(pady=5)

        tk.Button(self, text="Master List of Memberships",
                  command=self.members_report).pack(pady=5)

        tk.Button(self, text="Active Issues",
                  command=self.active_issues_report).pack(pady=5)

        tk.Button(self, text="Overdue Returns",
                  command=self.overdue_report).pack(pady=5)

        tk.Button(self, text="Back",
                  command=self.go_home).pack(pady=20)

    # =================================
    # NAVIGATION
    # =================================

    def go_home(self):
        self.destroy()
        if self.master.current_user["role"] == "admin":
            from screens.admin_home import AdminHome
            AdminHome(self.master)
        else:
            from screens.user_home import UserHome
            UserHome(self.master)

    def clear(self):
        for widget in self.winfo_children():
            widget.destroy()

    def create_scrollable_area(self):
        canvas = tk.Canvas(self)
        scrollbar = tk.Scrollbar(self, orient="vertical",
                                 command=canvas.yview)

        scroll_frame = tk.Frame(canvas)

        scroll_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window((0, 0), window=scroll_frame,
                             anchor="nw")

        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        return scroll_frame

    # =================================
    # MASTER BOOK LIST
    # =================================

    def books_report(self):
        self.clear()

        tk.Label(self, text="Master List of Books",
                 font=("Arial", 14)).pack(pady=10)

        frame = self.create_scrollable_area()

        if not books:
            tk.Label(frame, text="No books available").pack()
        else:
            for b in books:
                tk.Label(
                    frame,
                    text=f"{b.serial_no} | {b.title} | {b.author} | "
                         f"{b.category} | {b.type} | "
                         f"{'Available' if b.available else 'Issued'}"
                ).pack(anchor="w")

        tk.Button(self, text="Back",
                  command=lambda: self.__init__(self.master)).pack(pady=10)

    # =================================
    # MEMBERSHIP REPORT
    # =================================

    def members_report(self):
        self.clear()

        tk.Label(self, text="Master List of Memberships",
                 font=("Arial", 14)).pack(pady=10)

        frame = self.create_scrollable_area()

        if not memberships:
            tk.Label(frame, text="No memberships found").pack()
        else:
            for m in memberships:
                tk.Label(
                    frame,
                    text=f"{m.membership_no} | {m.first_name} "
                         f"{m.last_name} | "
                         f"Start: {m.start_date} | "
                         f"End: {m.end_date}"
                ).pack(anchor="w")

        tk.Button(self, text="Back",
                  command=lambda: self.__init__(self.master)).pack(pady=10)

    # =================================
    # ACTIVE ISSUES
    # =================================

    def active_issues_report(self):
        self.clear()

        tk.Label(self, text="Active Issues",
                 font=("Arial", 14)).pack(pady=10)

        frame = self.create_scrollable_area()

        active_found = False

        for issue in issued_books:
            if not issue.returned:
                active_found = True
                tk.Label(
                    frame,
                    text=f"{issue.book.serial_no} | "
                         f"{issue.book.title} | "
                         f"Member: {issue.member.membership_no} | "
                         f"Issue: {issue.issue_date} | "
                         f"Return: {issue.return_date}"
                ).pack(anchor="w")

        if not active_found:
            tk.Label(frame, text="No Active Issues").pack()

        tk.Button(self, text="Back",
                  command=lambda: self.__init__(self.master)).pack(pady=10)

    # =================================
    # OVERDUE RETURNS
    # =================================

    def overdue_report(self):
        self.clear()

        tk.Label(self, text="Overdue Returns",
                 font=("Arial", 14)).pack(pady=10)

        frame = self.create_scrollable_area()

        today = datetime.date.today()
        overdue_found = False

        for issue in issued_books:
            if not issue.returned and issue.return_date < today:
                overdue_found = True
                days = (today - issue.return_date).days
                tk.Label(
                    frame,
                    text=f"{issue.book.serial_no} | "
                         f"{issue.book.title} | "
                         f"Member: {issue.member.membership_no} | "
                         f"Overdue by {days} days"
                ).pack(anchor="w")

        if not overdue_found:
            tk.Label(frame, text="No Overdue Books").pack()

        tk.Button(self, text="Back",
                  command=lambda: self.__init__(self.master)).pack(pady=10)
