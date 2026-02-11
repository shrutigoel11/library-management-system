import tkinter as tk
from tkinter import messagebox
import datetime

from data_store import books, memberships, issued_books
from models import Issue
from validations import validate_not_empty, calculate_fine


class TransactionsScreen(tk.Frame):

    def __init__(self, master):
        super().__init__(master)
        self.pack(fill="both", expand=True)

        tk.Label(self, text="Transactions",
                 font=("Arial", 16)).pack(pady=10)

        tk.Button(self, text="Check Book Availability",
                  command=self.search_screen).pack(pady=5)

        tk.Button(self, text="Issue Book",
                  command=self.issue_screen).pack(pady=5)

        tk.Button(self, text="Return Book",
                  command=self.return_screen).pack(pady=5)

        tk.Button(self, text="Back",
                  command=self.go_home).pack(pady=20)

    # ===============================
    # NAVIGATION
    # ===============================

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

    # ===============================
    # SEARCH BOOK
    # ===============================

    def search_screen(self):
        self.clear()

        tk.Label(self, text="Search Book",
                 font=("Arial", 14)).pack()

        self.error = tk.Label(self, fg="red")
        self.error.pack()

        tk.Label(self, text="Book Name").pack()
        self.search_name = tk.Entry(self)
        self.search_name.pack()

        tk.Button(self, text="Search",
                  command=self.show_results).pack(pady=10)

        tk.Button(self, text="Back",
                  command=self.__init__).pack()

    def show_results(self):
        name = self.search_name.get()

        if not validate_not_empty(name):
            self.error.config(text="Enter book name")
            return

        self.clear()
        tk.Label(self, text="Search Results",
                 font=("Arial", 14)).pack()

        self.selected_book = tk.StringVar()

        found = False

        for book in books:
            if name.lower() in book.title.lower():
                found = True

                frame = tk.Frame(self)
                frame.pack(fill="x")

                tk.Label(frame,
                         text=f"{book.title} | {book.author} | "
                              f"{'Available' if book.available else 'Not Available'}"
                         ).pack(side="left")

                if book.available:
                    tk.Radiobutton(frame,
                                   variable=self.selected_book,
                                   value=book.serial_no).pack(side="right")

        if not found:
            tk.Label(self, text="No books found").pack()

        tk.Button(self, text="Back",
                  command=self.go_home).pack(pady=10)

    # ===============================
    # ISSUE BOOK
    # ===============================

    def issue_screen(self):
        self.clear()

        tk.Label(self, text="Issue Book",
                 font=("Arial", 14)).pack()

        self.error = tk.Label(self, fg="red")
        self.error.pack()

        tk.Label(self, text="Membership No").pack()
        self.member_no = tk.Entry(self)
        self.member_no.pack()

        tk.Label(self, text="Book Serial No").pack()
        self.book_serial = tk.Entry(self)
        self.book_serial.pack()

        tk.Button(self, text="Confirm",
                  command=self.issue_book).pack(pady=10)

        tk.Button(self, text="Cancel",
                  command=self.go_home).pack()

    def issue_book(self):
        member_id = self.member_no.get()
        serial = self.book_serial.get()

        if not validate_not_empty(member_id) or \
           not validate_not_empty(serial):
            self.error.config(text="All fields mandatory")
            return

        member = next((m for m in memberships
                       if m.membership_no == member_id), None)

        book = next((b for b in books
                     if b.serial_no == serial and b.available), None)

        if not member:
            self.error.config(text="Invalid membership")
            return

        if not book:
            self.error.config(text="Book not available")
            return

        issue_date = datetime.date.today()
        return_date = issue_date + datetime.timedelta(days=15)

        issue = Issue(book, member, issue_date, return_date)
        issued_books.append(issue)

        book.available = False

        messagebox.showinfo("Success", "Book Issued Successfully")
        self.go_home()

    # ===============================
    # RETURN BOOK
    # ===============================

    def return_screen(self):
        self.clear()

        tk.Label(self, text="Return Book",
                 font=("Arial", 14)).pack()

        self.error = tk.Label(self, fg="red")
        self.error.pack()

        tk.Label(self, text="Book Serial No").pack()
        self.return_serial = tk.Entry(self)
        self.return_serial.pack()

        tk.Button(self, text="Confirm",
                  command=self.process_return).pack(pady=10)

        tk.Button(self, text="Cancel",
                  command=self.go_home).pack()

    def process_return(self):
        serial = self.return_serial.get()

        issue = next((i for i in issued_books
                      if i.book.serial_no == serial and not i.returned),
                     None)

        if not issue:
            self.error.config(text="Invalid Serial No")
            return

        fine = calculate_fine(issue.return_date)

        issue.book.available = True
        issue.returned = True

        if fine > 0:
            self.fine_screen(fine)
        else:
            messagebox.showinfo("Success",
                                "Transaction completed successfully")
            self.go_home()

    # ===============================
    # FINE SCREEN
    # ===============================

    def fine_screen(self, fine_amount):
        self.clear()

        tk.Label(self, text="Fine Payment",
                 font=("Arial", 14)).pack()

        tk.Label(self,
                 text=f"Fine Amount: ₹{fine_amount}").pack(pady=10)

        self.paid = tk.BooleanVar()

        tk.Checkbutton(self,
                       text="Fine Paid",
                       variable=self.paid).pack()

        self.error = tk.Label(self, fg="red")
        self.error.pack()

        tk.Button(self, text="Confirm",
                  command=lambda:
                  self.complete_transaction(fine_amount)
                  ).pack(pady=10)

    def complete_transaction(self, fine_amount):
        if fine_amount > 0 and not self.paid.get():
            self.error.config(
                text="You must check Fine Paid to proceed")
            return

        messagebox.showinfo("Success",
                            "Transaction completed successfully")
        self.go_home()
