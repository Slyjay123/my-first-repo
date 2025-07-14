import tkinter as tk
import subprocess
import sys
import os
root = tk.Tk()
import sqlite3
root.geometry("300x300")
def exit():
    root.destroy()
def save():
    root.destroy()
    
tk.Label(root,text="username").place(x=40, y=60)
tk.Entry(root).place(x=100, y=60)

tk.Label(root,text="password").place(x=40, y=60)
tk.Entry(root).place(x=100, y=60)

tk.Button(root,text="login", command=save).place(x=20, y=200)

tk.Button(root,text="Register", command=exit).place(20, y=200)
root.mainloop()





