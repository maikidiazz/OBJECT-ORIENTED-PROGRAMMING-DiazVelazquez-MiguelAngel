import tkinter as tk
from Views.home_view import HomeView

if __name__ == "__main__":
    root = tk.Tk()
    app = HomeView(root)
    root.mainloop()
