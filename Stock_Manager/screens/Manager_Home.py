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

itemsdin={}

def populaterecv3(a):
    _3val = db.populaterecv3_one(a)
    tree1.delete(*tree1.get_children())
    for val in _3val:
        tree1.insert("",'end',text=val[0],values=(val[1],val[2],val[3]))

def populatedisp3(a):
    _3val = db.populatedisp3_one(a)
    tree1.delete(*tree1.get_children())
    for val in _3val:
        tree1.insert("",'end',text=val[0],values=(val[1],val[2],val[3]))

def populatecanc3(a):
    _3val = db.populatecanc3_one(a)
    tree3.delete(*tree3.get_children())
    for val in _3val:
        tree3.insert("",'end',text=val[0],values=(val[1],val[2],val[3]))

def populateord3(a):
    _3val = db.populateorde3_one(a)
    tree3.delete(*tree3.get_children())
    for val in _3val:
        tree3.insert("",'end',text=val[0],values=(val[1],val[2],val[3]))

def populateordd3(a):
    _3val = db.populateordd3_one(a)
    tree3.delete(*tree3.get_children())
    for val in _3val:
        tree3.insert("",'end',text=val[0],values=(val[1],val[2],val[3]))

brn_id = ''

font1 = ('arial 18 bold')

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

def resettimeline():
    global ditm_lab,detm_lab,ctm_lab,otm_lab
    ditm_lab.configure(text='')
    detm_lab.configure(text='')
    ctm_lab.configure(text='')
    otm_lab.configure(text='')

def selectItem1(a):
    if len(tree3.selection()) > 0:
        tree3.selection_remove(tree3.selection()[0])
    curItem = tree1.focus()
    s = tree1.item(curItem)
    showtimeline(s['text'])

def selectItem2(a):
    if len(tree1.selection()) > 0:
        tree1.selection_remove(tree1.selection()[0])
    curItem = tree3.focus()
    s = tree3.item(curItem)
    showtimeline(s['text'])

left = Frame(win,width=700,height=720,bg="lightgreen")
left.pack(side=LEFT)

icons_path = '../images/icons/'
htm_image = PhotoImage(file=icons_path+'htimeline.png')

font2 = ('arial 11 bold')

ctm_lab = Label(left,text='',   #put gallery image instead of icon
                            font=font2,fg='black',
                            bg='lightgreen')
ctm_lab.place(x=110,y=540)

otm_lab = Label(left,text='',   #put gallery image instead of icon
                            font=font2,fg='black',
                            bg='lightgreen')
otm_lab.place(x=245,y=540)

ditm_lab = Label(left,text='',   #put gallery image instead of icon
                            font=font2,fg='black',
                            bg='lightgreen')
ditm_lab.place(x=365,y=540)

detm_lab = Label(left,text='',   #put gallery image instead of icon
                            font=font2,fg='black',
                            bg='lightgreen')
detm_lab.place(x=515,y=540)

timeline_bg  = Label(left,image=htm_image,height=60,width=480)
timeline_bg.place(x=110,y=560)

right = Frame(win,width=500,height=720,bg="steelblue")
right.pack(side=RIGHT)

def change3v1(a=0):
    global brn_id
    print('Prinitng BID : ',brn_id)
    seleop1 = cb1.get()
    if seleop1=='Recieved':
        populaterecv3(brn_id)
    elif seleop1=='Dispatched':
        populatedisp3(brn_id)

op1 = ['Dispatched','Recieved']
cb1 = ttk.Combobox(right,values=op1,width=10,height=20)
cb1.place(x=50,y=50)
cb1.current(0)
cb1.bind("<<ComboboxSelected>>",change3v1)

def updrecv():
    sta = cb1.get()
    if sta=='Dispatched':
        cureitem = tree1.focus()
        seldet = tree1.item(cureitem)
        oid=seldet['text']
        now = datetime.now()
        today_date = now.strftime("%d-%m-%Y")
        db.updrecvfromman(oid,today_date)
        tree1.delete(cureitem)
        resettimeline()

recvbtn = Button(right,text='Recieved',width=10,height=1,fg='black',
                bg='White',command=updrecv)
recvbtn.place(x=150,y=50)

rig1 = Frame(right,width=200,height=100,bg="steelblue")
rig1.place(x=50,y=100)

tree1 = ttk.Treeview(rig1, selectmode='browse',height=5)
tree1.pack(side='left')
#tree1.place(x=600,y=300) check how to delete an item from tree3

vsb1 = ttk.Scrollbar(rig1, orient="vertical", command=tree1.yview)
vsb1.pack(side='right', fill='y')
#vsb1.pack(side='right',fill='y')

tree1.configure(yscrollcommand=vsb1.set)
tree1.bind('<ButtonRelease-1>', selectItem1)

tree1["columns"] = ("1", "2","3")
tree1['show'] = 'headings'
tree1.column("1", width=100, anchor='c')
tree1.column("2", width=100, anchor='c')
tree1.column("3", width=100, anchor='c')
tree1.heading("1", text="Item")
tree1.heading("2", text="Quantity")
tree1.heading("3", text="Date")

def change3v2(a=0):
    global brn_id
    print('Prinitng BID : ',brn_id)
    seleop2 = cb2.get()
    if seleop2=='Order':
        populateord3(brn_id)
    elif seleop2=='Cancelled':
        populatecanc3(brn_id)
    elif seleop2=='Ordered':
        populateordd3(brn_id)

op2 = ['Order','Cancelled','Ordered']
cb2 = ttk.Combobox(right,values=op2,width=10)
cb2.place(x=50,y=250)
cb2.current(0)
cb2.bind("<<ComboboxSelected>>",change3v2)

rig3 = Frame(right,width=200,height=100,bg="steelblue")
rig3.place(x=50,y=300)

tree3 = ttk.Treeview(rig3, selectmode='browse',height=5)
tree3.pack(side='left')
#tree3.place(x=600,y=300)

vsb3 = ttk.Scrollbar(rig3, orient="vertical", command=tree3.yview)
vsb3.pack(side='right', fill='y')
#vsb3.pack(side='right',fill='y')


tree3.configure(yscrollcommand=vsb3.set)
tree3.bind('<ButtonRelease-1>', selectItem2)

tree3["columns"] = ("1", "2","3")
tree3['show'] = 'headings'
tree3.column("1", width=100, anchor='c')
tree3.column("2", width=100, anchor='c')
tree3.column("3", width=100, anchor='c')
tree3.heading("1", text="Item")
tree3.heading("2", text="Quantity")
tree3.heading("3", text="Date")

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

def setMan():
    global brn_id,manager_name,branch_name
    man_res = list(db.getmandet(sys.argv[1]))
    #print('Man_res',man_res)
    brn_id = man_res[0][1]
    #print('Branch ID : ',brn_id)
    manager_name.configure(text=man_res[0][0])
    branch_name.configure(text=man_res[0][2])
    populatedisp3(brn_id)
    populateord3(brn_id)

def openstat():
    win.destroy()
    os.system('python Statistics.py '+sys.argv[1]+' False')

def closemanh():
    win.destroy()
    os.system('python main.py')

icons_path = '../images/icons/'
stat_image = PhotoImage(file=icons_path+'Stat.png')

statbtn = Button(image=stat_image,width=50,height=50,bd=0,
                    highlightthickness=0,bg='lightgreen',command = openstat)
statbtn.place(x=575,y=15)

exit_image = PhotoImage(file=icons_path+'Exit.png')

exitbtn = Button(image=exit_image,width=50,height=50,bd=0,
                    highlightthickness=0,bg='lightgreen',command = closemanh)
exitbtn.place(x=635,y=15)

pro_name_label = Label(left,text='Name',
                            font=font1,fg='black',
                            bg='lightgreen')
pro_name_label.place(x=50,y=100)

def populatecombox():
    global cb,cmbv
    cmbv.clear()
    cmbv.append('Select Item')
    items = db.getlistofitems()
    for item in items:
        minid = {'IID':0,'ICOST':0,'ISTOCK':0,'IIMAGE':''}
        minid['IID']=item[0]
        minid['ICOST']=item[2]
        minid['ISTOCK']=item[3]
        minid['IIMAGE']=item[4]
        itemsdin[item[1]]=minid
    cmbv.extend(list(itemsdin.keys()))
    cb.configure(values=cmbv)

picpath = '../images/products/'

#course = ['Java','Python','C','C++'] #to be changed


#Here we need a combobox and then display image of the product

def callbackFunc(event):
     global test_img
     pronam = cb.get()
     new_img = ImageTk.PhotoImage(Image.open(picpath+itemsdin[pronam]['IIMAGE']))
     display_img.configure(image=new_img)
     display_img.image = new_img
     #display_img.update()
     pro_stock_val.configure(text=itemsdin[pronam]['ISTOCK'])
     pro_qnt_entry.focus()

#course = []
cmbv = []
#course = list(itemsdin.keys())
cb = ttk.Combobox(left,values=cmbv,width=10)
populatecombox()
cb.place(x=150,y=100)
cb.current(0)
cb.bind("<<ComboboxSelected>>", callbackFunc)

#test_image = PhotoImage(file=picpath+'dell.jpg')
test_img = ImageTk.PhotoImage(Image.open(picpath+'Sele.png'))

display_img = Label(left,image = test_img,
                        bg='lightgreen',width=480,height=240)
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

pro_qnt_entry = Entry(left,width=7,font=font1)
pro_qnt_entry.place(x=180,y=450,height=30)

def resetfields():
    global pro_qnt_entry,pro_stock_val,display_img
    pro_qnt_entry.delete(0,tkinter.END)
    pro_stock_val.configure(text='000')
    display_img.configure(image=test_img)
    display_img.image=test_img
    populatecombox()
    resettimeline()
    cb.current(0)
    if len(tree1.selection()) > 0:
        tree1.selection_remove(tree1.selection()[0])
    if len(tree3.selection()) > 0:
        tree3.selection_remove(tree3.selection()[0])

#select an image

def place_order():
    #Check if its a empty string
    # check if its a number
    global cb2
    obj_name = cb.get()
    obj_stock = int(pro_stock_val['text'])
    obj_qnty = pro_qnt_entry.get()

    if obj_name=='Select Item':
        tkinter.messagebox.showwarning("Warning","Select an item!")
        return
    elif obj_qnty=='':
        tkinter.messagebox.showwarning("Warning","Fill the box!")
        return
    elif obj_stock==0:
        tkinter.messagebox.showwarning("Warning","No Stock!")
        return
    elif obj_stock<int(obj_qnty):
        tkinter.messagebox.showwarning("Warning","Order is more than stock!")
        return
    elif not str(obj_qnty).isnumeric():
        tkinter.messagebox.showwarning("Warning","Enter a number!")
        return
    elif obj_stock>150 and int(obj_qnty)>=obj_stock/2:
        tkinter.messagebox.showwarning("Warning","You can not take everything !")
        return

    obj_id = itemsdin[obj_name]['IID']
    now = datetime.now()
    today_date = now.strftime("%d-%m-%Y")
    #print(today_date)
    db.insertorder(obj_id,brn_id,obj_qnty,today_date)
    db.afterorder(obj_qnty,obj_id)
    tkinter.messagebox.showinfo("Success","Order Placed !")
    resetfields()
    cb2.current(0)
    populateord3(brn_id)

def resetbtn():
    global cb2
    resetfields()
    cb2.current(0)

order_btn = Button(left,text="Order",width=15,height=2,
                        bg="steelblue",command=place_order)
order_btn.place(x=290,y=445)

reset_btn = Button(left,text="Reset",width=15,height=2,
                        bg="Red",fg='White',command=resetbtn)
reset_btn.place(x=410,y=445)

setMan()
win.title('Manager Home')
win.geometry('1200x720+0+0')
win.resizable(False,False)
win.mainloop()
