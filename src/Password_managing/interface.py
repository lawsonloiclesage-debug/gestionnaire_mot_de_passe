import tkinter as tk

class PasswordManager:
    def __init__(self, name: "Password Manager"):
        self.root = tk.Tk()
        self.root.title = name
        self.root.geometry("500x500")
        self.root.resizable(0,0)

        main_title = tk.Label(self.root, text="Password Manager")
        main_title.pack()



        self.root.mainloop()




PasswordManagerr = PasswordManager("Password Manager")
