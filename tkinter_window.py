import tkinter as tk

class TkinterWindow:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Tkinter Window")
        self.window.geometry("300x300")
        self.create_grid()

    def create_grid(self):
        for i in range(3):
            for j in range(3):
                label = tk.Label(self.window, text=f"Row {i+1}, Column {j+1}")
                label.grid(row=i, column=j, padx=10, pady=10)

    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    window = TkinterWindow()
    window.run()