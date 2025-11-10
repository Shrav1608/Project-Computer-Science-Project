# -*- coding: utf-8 -*-
"""
Created on Mon Oct  7 18:50:46 2019

@author: srini
"""

from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk

win = Tk()

font1 = ('arial 18 bold')

left = Frame(win,width=700,height=720,bg="lightgreen")
left.pack(side=LEFT)

right = Frame(win,width=500,height=720,bg="steelblue")
right.pack(side=RIGHT)

man_can = Canvas(left,width=50,height=50,bd=0,
                        highlightthickness=0,bg='lightgreen')
man_can.place(x=50,y=50)
image1 = Image.open("../images/icons/Manager.png")
image1 = image1.resize((50,50),Image.Resampling.LANCZOS)
man_img = ImageTk.PhotoImage(image1,master=win)
man_can.create_image(0,0,anchor=NW,image=man_img)

manager_name = Label(left,text='Manager Name',
                            font=font1,fg='black',
                            bg='lightgreen')
manager_name.place(x=100,y=50)

bran_can = Canvas(left,width=50,height=50,bd=0,
                        highlightthickness=0,bg='lightgreen')
bran_can.place(x=280,y=50)
image2 = Image.open("../images/icons/Branch.png")
image2 = image2.resize((50,50),Image.Resampling.LANCZOS)
bran_img = ImageTk.PhotoImage(image2,master=win)
bran_can.create_image(0,0,anchor=NW,image=bran_img)

branch_name = Label(left,text='Branch Name',
                            font=font1,fg='black',
                            bg='lightgreen')
branch_name.place(x=330,y=50)

pro_name_label = Label(left,text='Name',
                            font=font1,fg='black',
                            bg='lightgreen')
pro_name_label.place(x=50,y=100)

course = ['Java','Python','C','C++']
cb = ttk.Combobox(win,values=course,width=10)
cb.place(x=150,y=100)
cb.current(0)

#Here we need a combobox and then display image of the product
display_img = Label(left,text='',
                            font=font1,fg='black',
                            bg='red',width=30,height=8)
display_img.place(x=50,y=150)

pro_stock_label = Label(left,text='Stock',
                            font=font1,fg='black',
                            bg='lightgreen')
pro_stock_label.place(x=50,y=400)

pro_stock_val = Label(left,text='000',
                            font=font1,fg='black',
                            bg='lightgreen')
pro_stock_val.place(x=150,y=400)

pro_qnt_label = Label(left,text='Quantity',
                            font=font1,fg='black',
                            bg='lightgreen')
pro_qnt_label.place(x=50,y=450)

pro_qnt_entry = Entry(left,width=30)
pro_qnt_entry.place(x=180,y=450)

order_btn = Button(left,text="Order",width=20,height=2,
                        bg="steelblue")
order_btn.place(x=300,y=490)

win.geometry('1200x720+0+0')

win.mainloop()
