
import tkinter as tk
from view.student_view import StudentView


if __name__ == "__main__":

    root = tk.Tk()

    app = StudentView(root)

    root.mainloop()