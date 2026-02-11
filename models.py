import datetime
import uuid

class Book:
    def __init__(self, title, author, category, cost, procurement_date, book_type):
        self.serial_no = str(uuid.uuid4())[:8]
        self.title = title
        self.author = author
        self.category = category
        self.cost = cost
        self.procurement_date = procurement_date
        self.type = book_type  # Book or Movie
        self.available = True


class Membership:
    def __init__(self, first_name, last_name, contact, duration_months):
        self.membership_no = str(uuid.uuid4())[:6]
        self.first_name = first_name
        self.last_name = last_name
        self.contact = contact
        self.start_date = datetime.date.today()
        self.end_date = self.start_date + datetime.timedelta(days=30*duration_months)
        self.active = True


class Issue:
    def __init__(self, book_serial, member_no):
        self.book_serial = book_serial
        self.member_no = member_no
        self.issue_date = datetime.date.today()
        self.return_date = self.issue_date + datetime.timedelta(days=15)
        self.actual_return_date = None
        self.fine = 0
        self.fine_paid = False
