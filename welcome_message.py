import tkinter as tk
from tkinter import messagebox

#create the main window
window = tk.TK()
window.title("python programming")
window.geometry("300*200")

#function to show message when button is clicked 
def show_welcome():
    messagebox.showinfo("welcome",
"Welcome To Python Programming class")
    
#create and place the button
button = tk.Button(window,
text="click Me",
command=show_welcome)
button.pack(pady=20)

#start the main loop
window.mainloop()
    


                   



          