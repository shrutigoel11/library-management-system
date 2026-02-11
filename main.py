import tkinter as tk
from screens.login_screen import LoginScreen

class LibraryApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Library Management System")
        self.geometry("800x600")
        self.current_user = None
        self.show_login()

    def show_login(self):
        LoginScreen(self)

if __name__ == "__main__":
    app = LibraryApp()
    app.mainloop()
