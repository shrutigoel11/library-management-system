import tkinter as tk
from tkinter import messagebox
import datetime

from data_store import books, memberships
from models import Book, Membership
from validations import validate_not_empty


class MaintenanceScreen(tk.Frame):

    def __init__(self, master):
        super().__init__(master)
        self.pack(fill="both", expand=True)

        tk.Label(self, text="Maintenance", font=("Arial", 16)).pack(pady=10)

        tk.Button(self, text="Add Membership",
                  command=self.add_membership_screen).pack(pady=5)

        tk.Button(self, text="Add Book/Movie",
                  command=self.add_book_screen).pack(pady=5)

        tk.Button(self, text="Back",
                  command=self.go_home).pack(pady=20)

    # ============================
    # NAVIGATION
    # ============================

    def go_home(self):
        self.destroy()
        from screens.admin_home import AdminHome
        AdminHome(self.master)

    # ============================
    # ADD MEMBERSHIP
    # ============================

    def add_membership_screen(self):
        self.clear()

        tk.Label(self, text="Add Membership", font=("Arial", 14)).pack(pady=5)

        self.error_label = tk.Label(self, text="", fg="red")
        self.error_label.pack()

        tk.Label(self, text="First Name").pack()
        self.first_name = tk.Entry(self)
        self.first_name.pack()

        tk.Label(self, text="Last Name").pack()
        self.last_name = tk.Entry(self)
        self.last_name.pack()

        tk.Label(self, text="Contact").pack()
        self.contact = tk.Entry(self)
        self.contact.pack()

        tk.Label(self, text="Membership Duration").pack()

        self.duration = tk.IntVar(value=6)  # default 6 months

        tk.Radiobutton(self, text="6 Months", variable=self.duration,
                       value=6).pack()
        tk.Radiobutton(self, text="1 Year", variable=self.duration,
                       value=12).pack()
        tk.Radiobutton(self, text="2 Years", variable=self.duration,
                       value=24).pack()

        tk.Button(self, text="Confirm",
                  command=self.save_membership).pack(pady=10)

        tk.Button(self, text="Cancel",
                  command=self.go_home).pack()

    def save_membership(self):
        if not validate_not_empty(self.first_name.get()) or \
           not validate_not_empty(self.last_name.get()) or \
           not validate_not_empty(self.contact.get()):

            self.error_label.config(
                text="All fields are mandatory.")
            return

        member = Membership(
            self.first_name.get(),
            self.last_name.get(),
            self.contact.get(),
            self.duration.get()
        )

        memberships.append(member)

        messagebox.showinfo("Success",
                            f"Membership Created: {member.membership_no}")

        self.go_home()

    # ============================
    # ADD BOOK
    # ============================

    def add_book_screen(self):
        self.clear()

        tk.Label(self, text="Add Book/Movie",
                 font=("Arial", 14)).pack(pady=5)

        self.error_label = tk.Label(self, text="", fg="red")
        self.error_label.pack()

        self.book_type = tk.StringVar(value="Book")  # default Book

        tk.Radiobutton(self, text="Book",
                       variable=self.book_type,
                       value="Book").pack()

        tk.Radiobutton(self, text="Movie",
                       variable=self.book_type,
                       value="Movie").pack()

        tk.Label(self, text="Title").pack()
        self.title = tk.Entry(self)
        self.title.pack()

        tk.Label(self, text="Author").pack()
        self.author = tk.Entry(self)
        self.author.pack()

        tk.Label(self, text="Category").pack()
        self.category = tk.Entry(self)
        self.category.pack()

        tk.Label(self, text="Cost").pack()
        self.cost = tk.Entry(self)
        self.cost.pack()

        tk.Label(self, text="Quantity (default 1)").pack()
        self.quantity = tk.Entry(self)
        self.quantity.insert(0, "1")
        self.quantity.pack()

        tk.Button(self, text="Confirm",
                  command=self.save_book).pack(pady=10)

        tk.Button(self, text="Cancel",
                  command=self.go_home).pack()

    def save_book(self):
        if not all([
            validate_not_empty(self.title.get()),
            validate_not_empty(self.author.get()),
            validate_not_empty(self.category.get()),
            validate_not_empty(self.cost.get())
        ]):
            self.error_label.config(
                text="All fields are mandatory.")
            return

        try:
            qty = int(self.quantity.get())
        except:
            self.error_label.config(
                text="Quantity must be a number.")
            return

        for _ in range(qty):
            book = Book(
                title=self.title.get(),
                author=self.author.get(),
                category=self.category.get(),
                cost=self.cost.get(),
                procurement_date=datetime.date.today(),
                book_type=self.book_type.get()
            )
            books.append(book)

        messagebox.showinfo("Success",
                            f"{qty} {self.book_type.get()} added.")

        self.go_home()

    # ============================
    # UTILITY
    # ============================

    def clear(self):
        for widget in self.winfo_children():
            widget.destroy()
