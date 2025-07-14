import tkinter as tk

root = tk.Tk()
#root.geometry("250*150) . to set the size of your screen frame
label = tk.Label(root, text='PYTHON CLASS').place(x=70,y=20)


'''
button = tk.Button(root, text='click me', command=lambda: print('welcome to python class')).place(x=20,)
'''

def sayHi():
    label = tk.Label(root, text='Welcome to python class').place(x=50,y=130)

button = tk.Button(root, text='click me', command=sayHi).place(x=20,y=250)

namelabel = tk.Label(root, text='students Name').place(x=20,y=150)
nameEntry = tk.Entry(root).place(x=50,y=250)

root.mainloop()
    


                   



          