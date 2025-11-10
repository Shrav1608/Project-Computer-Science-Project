from tkinter import *
from tkinter import ttk
import tkinter.messagebox
from PIL import Image,ImageTk
from Backend import Database
from datetime import datetime
import sys
import os
#import Statistics

win = Tk()
db = Database()

bg1 = 'lightgreen'
font1 = ('arial 14 bold')
fg1 = 'black'

mainf = Frame(win,width=1200,height=720,bg=bg1)
mainf.pack(side=LEFT)

order_label = Label(mainf,text="Orders",font = font1,fg=fg1,
                    bg=bg1)
order_label.place(x=50,y=120)

def ondispbtn():
    cureitem = tree1.focus()
    if cureitem!='':
        seldet = tree1.item(cureitem)
        oid=seldet['text']
        now = datetime.now()
        today_date = now.strftime("%d-%m-%Y")
        db.updostat4admin(oid,today_date,1)
        tree1.delete(cureitem)
        populate3v2()
        resettimeline()

def oncancbtn():
    cureitem = tree1.focus()
    if cureitem!='':
        seldet = tree1.item(cureitem)
        print(seldet)
        oid=seldet['text']
        oname = seldet['values'][0]
        oqnty = seldet['values'][2]
        now = datetime.now()
        today_date = now.strftime("%d-%m-%Y")
        db.updostat4admin(oid,today_date,0)
        db.updoncancel(oname,str(oqnty))
        tree1.delete(cureitem)
        populate3v4()
        resettimeline()

dispbtn = Button(mainf,text='Dispatch',width=10,height=1,fg='black',
                bg='White',command=ondispbtn)
dispbtn.place(x=150,y=120)

cancbtn = Button(mainf,text='Cancel',width=10,height=1,fg='black',
                bg='White',command=oncancbtn)
cancbtn.place(x=250,y=120)

rig1 = Frame(mainf,width=200,height=100,bg="steelblue")
rig1.place(x=50,y=155)

tree1 = ttk.Treeview(rig1, selectmode='browse',height=7)
tree1.pack(side='left')
#tree1.place(x=600,y=300) check how to delete an item from tree3

vsb1 = ttk.Scrollbar(rig1, orient="vertical", command=tree1.yview)
vsb1.pack(side='right', fill='y')
#vsb1.pack(side='right',fill='y')

tree1.configure(yscrollcommand=vsb1.set)
def selectItem1(a):
    if len(tree4.selection()) > 0:
        tree4.selection_remove(tree4.selection()[0])
    if len(tree2.selection()) > 0:
        tree2.selection_remove(tree2.selection()[0])
    if len(tree3.selection()) > 0:
        tree3.selection_remove(tree3.selection()[0])
    curItem = tree1.focus()
    s = tree1.item(curItem)
    showtimeline(s['text'])
tree1.bind('<ButtonRelease-1>', selectItem1)

tree1["columns"] = ("1", "2","3","4")
tree1['show'] = 'headings'
tree1.column("1", width=100, anchor='c')
tree1.column("2", width=100, anchor='c')
tree1.column("3", width=100, anchor='c')
tree1.column("4", width=100, anchor='c')
tree1.heading("1", text="Item")
tree1.heading("2", text="Branch")
tree1.heading("3", text="Quantity")
tree1.heading("4", text="Date")

dispatch_label = Label(mainf,text="Dispatched",font = font1,fg=fg1,
                    bg=bg1)
dispatch_label.place(x=510,y=120)

rig2 = Frame(mainf,width=200,height=100,bg="steelblue")
rig2.place(x=510,y=155)

tree2 = ttk.Treeview(rig2, selectmode='browse',height=7)
tree2.pack(side='left')
#tree1.place(x=600,y=300) check how to delete an item from tree3

vsb2 = ttk.Scrollbar(rig2, orient="vertical", command=tree2.yview)
vsb2.pack(side='right', fill='y')
#vsb1.pack(side='right',fill='y')


tree2.configure(yscrollcommand=vsb2.set)
def selectItem2(a):
    if len(tree1.selection()) > 0:
        tree1.selection_remove(tree1.selection()[0])
    if len(tree4.selection()) > 0:
        tree4.selection_remove(tree4.selection()[0])
    if len(tree3.selection()) > 0:
        tree3.selection_remove(tree3.selection()[0])
    curItem = tree2.focus()
    s = tree2.item(curItem)
    showtimeline(s['text'])
tree2.bind('<ButtonRelease-1>', selectItem2)

tree2["columns"] = ("1", "2","3","4")
tree2['show'] = 'headings'
tree2.column("1", width=100, anchor='c')
tree2.column("2", width=100, anchor='c')
tree2.column("3", width=100, anchor='c')
tree2.column("4", width=100, anchor='c')
tree2.heading("1", text="Item")
tree2.heading("2", text="Branch")
tree2.heading("3", text="Quantity")
tree2.heading("4", text="Date")

recieved_label = Label(mainf,text="Recieved",font = font1,fg=fg1,
                    bg=bg1)
recieved_label.place(x=50,y=350)

rig3 = Frame(mainf,width=200,height=100,bg="steelblue")
rig3.place(x=50,y=385)

tree3 = ttk.Treeview(rig3, selectmode='browse',height=7)
tree3.pack(side='left')
#tree1.place(x=600,y=300) check how to delete an item from tree3

vsb3 = ttk.Scrollbar(rig3, orient="vertical", command=tree3.yview)
vsb3.pack(side='right', fill='y')
#vsb1.pack(side='right',fill='y')


tree3.configure(yscrollcommand=vsb3.set)
def selectItem3(a):
    if len(tree1.selection()) > 0:
        tree1.selection_remove(tree1.selection()[0])
    if len(tree2.selection()) > 0:
        tree2.selection_remove(tree2.selection()[0])
    if len(tree4.selection()) > 0:
        tree4.selection_remove(tree4.selection()[0])
    curItem = tree3.focus()
    s = tree3.item(curItem)
    showtimeline(s['text'])
tree3.bind('<ButtonRelease-1>', selectItem3)

tree3["columns"] = ("1", "2","3","4")
tree3['show'] = 'headings'
tree3.column("1", width=100, anchor='c')
tree3.column("2", width=100, anchor='c')
tree3.column("3", width=100, anchor='c')
tree3.column("4", width=100, anchor='c')
tree3.heading("1", text="Item")
tree3.heading("2", text="Branch")
tree3.heading("3", text="Quantity")
tree3.heading("4", text="Date")

cancelled_label = Label(mainf,text="Cancelled",font = font1,fg=fg1,
                    bg=bg1)
cancelled_label.place(x=510,y=350)

rig4 = Frame(mainf,width=200,height=100,bg="steelblue")
rig4.place(x=510,y=385)

tree4 = ttk.Treeview(rig4, selectmode='browse',height=7)
tree4.pack(side='left')
#tree1.place(x=600,y=300) check how to delete an item from tree3

vsb4 = ttk.Scrollbar(rig4, orient="vertical", command=tree4.yview)
vsb4.pack(side='right', fill='y')
#vsb1.pack(side='right',fill='y')


tree4.configure(yscrollcommand=vsb4.set)
def selectItem4(a):
    if len(tree1.selection()) > 0:
        tree1.selection_remove(tree1.selection()[0])
    if len(tree2.selection()) > 0:
        tree2.selection_remove(tree2.selection()[0])
    if len(tree3.selection()) > 0:
        tree3.selection_remove(tree3.selection()[0])
    curItem = tree4.focus()
    s = tree4.item(curItem)
    showtimeline(s['text'])
tree4.bind('<ButtonRelease-1>', selectItem4)

tree4["columns"] = ("1", "2","3","4")
tree4['show'] = 'headings'
tree4.column("1", width=100, anchor='c')
tree4.column("2", width=100, anchor='c')
tree4.column("3", width=100, anchor='c')
tree4.column("4", width=100, anchor='c')
tree4.heading("1", text="Item")
tree4.heading("2", text="Branch")
tree4.heading("3", text="Quantity")
tree4.heading("4", text="Date")

def resettimeline():
    global ditm_lab,detm_lab,ctm_lab,otm_lab
    ditm_lab.configure(text='')
    detm_lab.configure(text='')
    ctm_lab.configure(text='')
    otm_lab.configure(text='')

def showtimeline(siid):
    global ditm_lab,detm_lab,ctm_lab,otm_lab
    dst = {'Cancelled':'','Ordered':'','Dispatched':'','Recieved':''}
    lst = db.getstid(str(siid))
    for i in lst:
        dst[i[0]]=i[1]
    ditm_lab.configure(text=dst['Dispatched'])
    detm_lab.configure(text=dst['Recieved'])
    ctm_lab.configure(text=dst['Cancelled'])
    otm_lab.configure(text=dst['Ordered'])

def populate3v1(): #ordered
    _3val = db.populateorde3()
    tree1.delete(*tree1.get_children())
    for val in _3val:
        tree1.insert("",'end',text=val[0],values=(val[1],val[2],val[3],val[4]))

def populate3v2(): #dispatched
    _3val = db.populatedisp3()
    tree2.delete(*tree2.get_children())
    for val in _3val:
        tree2.insert("",'end',text=val[0],values=(val[1],val[2],val[3],val[4]))

def populate3v3(): #recieved
    _3val = db.populaterecvc3()
    tree3.delete(*tree3.get_children())
    for val in _3val:
        tree3.insert("",'end',text=val[0],values=(val[1],val[2],val[3],val[4]))

def populate3v4(): #cancelled
    _3val = db.populatecanc3()
    tree4.delete(*tree4.get_children())
    for val in _3val:
        tree4.insert("",'end',text=val[0],values=(val[1],val[2],val[3],val[4]))

icons_path = '../images/icons/'

admn_image = PhotoImage(file=icons_path+'Admin.png')
admin_label = Label(mainf,image=admn_image,bg=bg1)
admin_label.place(x=50,y=15)

vtm_image = PhotoImage(file=icons_path+'vtimeline.png')

font2 = ('arial 11 bold')

ctm_lab = Label(mainf,text='',   #put gallery image instead of icon
                            font=font2,fg='black',
                            bg=bg1)
ctm_lab.place(x=1015,y=145)

otm_lab = Label(mainf,text='',   #put gallery image instead of icon
                            font=font2,fg='black',
                            bg=bg1)
otm_lab.place(x=1015,y=275)

ditm_lab = Label(mainf,text='',   #put gallery image instead of icon
                            font=font2,fg='black',
                            bg=bg1)
ditm_lab.place(x=1015,y=410)

detm_lab = Label(mainf,text='',   #put gallery image instead of icon
                            font=font2,fg='black',
                            bg=bg1)
detm_lab.place(x=1015,y=565)

timeline_bg  = Label(mainf,image=vtm_image,height=480,width=60)
timeline_bg.place(x=1100,y=120)

def refreshalltables():
    populate3v1()
    populate3v2()
    populate3v3()
    populate3v4()
    resettimeline()

refr_image = PhotoImage(file=icons_path+'Refresh1.png')
refrbtn = Button(mainf,image=refr_image,width=50,height=50,bd=0,
                    highlightthickness=0,bg=bg1,command = refreshalltables)
refrbtn.place(x=940,y=15)

def opensett():
    win.destroy()
    os.system('python Admin_Settings.py')

sett_image = PhotoImage(file=icons_path+'Sett.png')
settbtn = Button(mainf,image=sett_image,width=50,height=50,bd=0,
                    highlightthickness=0,bg=bg1,command = opensett)
settbtn.place(x=1000,y=15)

def openstat():
    win.destroy()
    os.system('python Statistics.py ADMIN True')

stat_image = PhotoImage(file=icons_path+'Stat.png')
statbtn = Button(mainf,image=stat_image,width=50,height=50,bd=0,
                    highlightthickness=0,bg=bg1,command = openstat)
statbtn.place(x=1060,y=15)

def closeadmnh():
    win.destroy()
    os.system('python Main.py')

exit_image = PhotoImage(file=icons_path+'Exit.png')
exitbtn = Button(mainf,image=exit_image,width=50,height=50,bd=0,
                    highlightthickness=0,bg=bg1,command = closeadmnh)
exitbtn.place(x=1120,y=15)

def initiate():
    populate3v1()
    populate3v2()
    populate3v3()
    populate3v4()

initiate()

win.title('Admin Home')
win.geometry('1200x720+0+0')
win.resizable(False,False)
win.mainloop()