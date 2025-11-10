from tkinter import *
from tkinter import ttk
import tkinter.messagebox
from PIL import Image,ImageTk
from Backend import Database
import os
import sys

'''
entry = tk.Entry(root)
new_text = "Example text"
entry.delete(0, tk.END)
entry.insert(0, new_text)
'''

win = Tk()
win.title('Admin Settings')

font1 = ('arial 18 bold')

db = Database()

selectedbrid = 0
selectedbrname = ''

selectedmngid=''
selectedmngname=''
selectedmngbran = 0

selecteditemid = 0
selecteditemname = ''
selecteditemcost = ''
selecteditemstock = ''
selecteditemimage = ''

def resetBranch():
    global selectedbrid,selectedbrname,brname_entry
    selectedbrid = selectedbrname = ''
    brname_entry.delete(0, tkinter.END)
    if len(tree1.selection()) > 0:
        tree1.selection_remove(tree1.selection()[0])

def deleteBranch():
    if(selectedbrid!=0):
        db.delete_branch(selectedbrid)
        tkinter.messagebox.showinfo("Success","Branch Removed")
        selected_item = tree1.selection()[0]
        print('For del',selected_item)
        tree1.delete(selected_item)
        resetBranch()
    else:
        tkinter.messagebox.showwarning("Warning","Select an item")

def updateBranch():
    global selectedbrid
    global brname_entry
    upd_name = brname_entry.get()
    if selectedbrid=='':
        tkinter.messagebox.showwarning("Warning","Select a Branch")
    elif upd_name=='':
        tkinter.messagebox.showwarning("Warning","No Blank fields")
    else:
        db.update_branch(selectedbrid,upd_name)
        resetBranch()
        load_all_branches()

def deleteManager():
    if(selectedmngid!=''):
        db.delete_manager(selectedmngid)
        db.del_man_user(selectedmngid)
        tkinter.messagebox.showinfo("Success","Manager Removed")
        selected_item = tree2.selection()[0]
        print('For del',selected_item)
        tree2.delete(selected_item)
        resetManger()
    else:
        tkinter.messagebox.showwarning("Warning","Select a Manager")

def selectBranch(a):
    global selectedbrid,selectedbrname,brname_entry
    curItem = tree1.focus()
    selbran = tree1.item(curItem)
    selectedbrid = selbran['values'][0]
    selectedbrname = selbran['values'][1]
    brname_entry.delete(0, tkinter.END)
    brname_entry.insert(0, selectedbrname)

def addManager():
    ent_id = mngid_entry.get()
    ent_id = str(ent_id).upper()
    ent_name = mngname_entry.get()
    ent_brcode = mbrname_entry.get()
    if(ent_id=='' or ent_name=='' or ent_brcode==''):
        tkinter.messagebox.showwarning("Warning","Please fill all the boxes")
    else:
        db.insert_manager(ent_id,ent_name,ent_brcode)
        db.add_man_user(ent_id)
        tkinter.messagebox.showinfo("Success","Manager Added")
        load_all_managers()
        resetManger()
#deselecting with mouse click    
def resetManger():
    global selectedmngid,selectedmngname,selectedmngbran
    global mngname_entry,mbrname_entry,mngid_entry
    selectedmngid = selectedmngname = selectedmngbran = ''
    mngname_entry.delete(0,tkinter.END)
    mbrname_entry.delete(0,tkinter.END)
    mngid_entry.delete(0,tkinter.END)
    load_all_managers()
    if len(tree2.selection()) > 0:
        tree2.selection_remove(tree2.selection()[0])

def updateManager():
    ent_name = mngname_entry.get()
    ent_brcode = mbrname_entry.get()
    if(ent_name=='' or ent_brcode==''):
        tkinter.messagebox.showwarning("Warning","Please fill all the boxes")
    elif(selectedmngid==''):
        tkinter.messagebox.showwarning("Warning","Select a manager")
    else:
        db.update_manager(selectedmngid,ent_name,ent_brcode)
        tkinter.messagebox.showinfo("Success","Manager Updated")
        load_all_managers()
        resetManger()

def selectManager(a):
    global selectedmngid,selectedmngname,selectedmngbran
    global mngname_entry,mbrname_entry
    curItem = tree2.focus()
    selman = tree2.item(curItem)
    selectedmngid = selman['values'][0]
    selectedmngname = selman['values'][1]
    #selectedmngbran = selman['values'][2]
    selectedmngbran = selman['text']
    mngname_entry.delete(0,tkinter.END)
    mngname_entry.insert(0,selectedmngname)
    mbrname_entry.delete(0,tkinter.END)
    mbrname_entry.insert(0,selectedmngbran)
    mngid_entry.delete(0,tkinter.END)
    mngid_entry.insert(0,selectedmngid)

def load_all_branches():
    tree1.delete(*tree1.get_children())
    branches = db.select_all_branches()
    for branch in branches:
        tree1.insert("",'end',text=branch[0],values=branch)

def selectItem(a):
    global selecteditemid,selecteditemname,selecteditemcost,selecteditemimage,selecteditemstock
    global itemcost_entry,itemimg_entry,itemnam_entry,itemstoc_entry
    curItem = tree3.focus()
    selite = tree3.item(curItem)
    selecteditemid = selite['values'][0]
    selecteditemname = selite['values'][1]
    selecteditemcost = selite['values'][2]
    selecteditemstock = selite['values'][3]
    selecteditemimage = selite['values'][4]
    itemnam_entry.delete(0,tkinter.END)
    itemnam_entry.insert(0,selecteditemname)
    itemcost_entry.delete(0,tkinter.END)
    itemcost_entry.insert(0,selecteditemcost)
    itemstoc_entry.delete(0,tkinter.END)
    itemstoc_entry.insert(0,selecteditemstock)
    itemimg_entry.delete(0,tkinter.END)
    itemimg_entry.insert(0,selecteditemimage)

def addItem():
    iname = itemnam_entry.get()
    icost = itemcost_entry.get()
    istoc = itemstoc_entry.get()
    iimage = itemimg_entry.get()
    if(iname=='' or icost=='' or istoc=='' or iimage==''):
        tkinter.messagebox.showwarning("Warning","Please fill all the boxes")
    else:
        db.insert_item(iname,icost,istoc,iimage)
        tkinter.messagebox.showinfo("Success","Item Added")
        load_all_items()
        resetItem()

def deleteItem():
    if(selecteditemid!=''):
        db.delete_item(selecteditemid)
        tkinter.messagebox.showinfo("Success","Item Removed")
        selected_item = tree3.selection()[0]
        tree3.delete(selected_item)
        resetItem()
    else:
        tkinter.messagebox.showwarning("Warning","Select an Item")

def resetItem():
    global selecteditemid,selecteditemcost,selecteditemstock,selecteditemimage
    global itemnam_entry,itemcost_entry,itemstoc_entry,itemimg_entry
    selecteditemid = selecteditemcost = selecteditemstock = selecteditemimage = ''
    itemnam_entry.delete(0,tkinter.END)
    itemcost_entry.delete(0,tkinter.END)
    itemstoc_entry.delete(0,tkinter.END)
    itemimg_entry.delete(0,tkinter.END)
    load_all_items()
    if len(tree3.selection()) > 0:
        tree3.selection_remove(tree3.selection()[0])

def update_item():
    global selecteditemid
    print(selecteditemid)
    global itemimg_entry,itemcost_entry,itemstoc_entry,itemnam_entry
    
    if selecteditemid=='' or selecteditemid==0:
        tkinter.messagebox.showwarning("Warning","Select an Item")
    else:
        ent_iname = itemnam_entry.get()
        ent_icost = itemcost_entry.get()
        ent_istoc = itemstoc_entry.get()
        ent_iimg = itemimg_entry.get()
        if(ent_iname=='' or ent_icost=='' or ent_istoc=='' or ent_iimg==''):
            tkinter.messagebox.showwarning("Warning","No Blank fields")
        else:
            db.update_item(selecteditemid,ent_iname,ent_icost,
                            ent_istoc,ent_iimg)
            resetItem()
            load_all_items()

def load_all_managers():
    tree2.delete(*tree2.get_children())
    Managers = db.select_all_managers()
    for Manager in Managers:
        tree2.insert("",'end',text=Manager[3],values=(Manager[:3]))

def load_all_items():
    tree3.delete(*tree3.get_children())
    Items = db.select_all_items()
    for Item in Items:
        tree3.insert("",'end',text=Item[0],values=Item)

def refresh_func():
    load_all_branches()
    load_all_managers()
    load_all_items()

def add_branch():
    brnam_ent_value = brname_entry.get()
    if(brnam_ent_value==''):
        tkinter.messagebox.showwarning("Warning","Please fill all the boxes")
    else:
        db.insert_branch(brnam_ent_value)
        tkinter.messagebox.showinfo("Success","Branch Added")
        load_all_branches()
        resetBranch()

bgcol1 = 'red'
bgcol2 = 'green'
bgcol3 = 'steelblue'

icons_path = '../images/icons/'

add_image = PhotoImage(file=icons_path+'Add.png')
del_image = PhotoImage(file=icons_path+'Delete.png')
upd_image = PhotoImage(file=icons_path+'Update.png')
res_image = PhotoImage(file=icons_path+'Reset.png')
ref_image = PhotoImage(file=icons_path+'Refresh.png')
gob_image = PhotoImage(file=icons_path+'Home.png')

left = Frame(win,width=400,height=720,bg=bgcol1)
left.pack(side=LEFT)

def gohome():
    win.destroy()
    os.system('python Admin_Home.py')

gob_btn = Button(left,image=gob_image,width=60,height=60,bg=bgcol1,bd=0,
                  highlightthickness=0,command=gohome)
gob_btn.place(x=15,y=15)

bran_can = Canvas(left,width=200,height=200,bd=0,
                        highlightthickness=0,bg=bgcol1)
bran_can.place(x=100,y=50)
image1 = Image.open("../images/icons/Branch.png")
image1 = image1.resize((200,200),Image.Resampling.LANCZOS)
bran_img = ImageTk.PhotoImage(image1,master=win)
bran_can.create_image(0,0,anchor=NW,image=bran_img)

brname_label = Label(left,text='Branch Name',
                            font=font1,fg='black',
                            bg=bgcol1)
brname_label.place(x=50,y=270)

brname_entry = Entry(left,width=45)
brname_entry.place(x=50,y=315)

badd_btn = Button(left,image=add_image,width=50,height=50,bg=bgcol1,bd=0,
                  highlightthickness=0,command=add_branch)
badd_btn.place(x=50,y=350)

bdel_btn = Button(left,image=del_image,width=50,height=50,bg=bgcol1,bd=0,
                        highlightthickness=0,command=deleteBranch)
bdel_btn.place(x=125,y=350)

bupd_btn = Button(left,image=upd_image,width=50,height=50,bg=bgcol1,bd=0,
                        highlightthickness=0,command=updateBranch)
bupd_btn.place(x=200,y=350)

bres_btn = Button(left,image=res_image,width=50,height=50,bg=bgcol1,bd=0,
                        highlightthickness=0,command=resetBranch)
bres_btn.place(x=275,y=350)

rig1 = Frame(left,width=200,height=100,bg="steelblue")
rig1.place(x=75,y=425)

tree1 = ttk.Treeview(rig1, selectmode='browse',height=5)
tree1.pack(side='left')
#tree4.place(x=600,y=300)

vsb1 = ttk.Scrollbar(rig1, orient="vertical", command=tree1.yview)
vsb1.pack(side='right', fill='y')
#vsb4.pack(side='right',fill='y')

tree1.configure(yscrollcommand=vsb1.set)
tree1.bind('<ButtonRelease-1>', selectBranch)

tree1["columns"] = ("1", "2")
tree1['show'] = 'headings'
tree1.column("1", width=100, anchor='c')
tree1.column("2", width=100, anchor='c')
tree1.heading("1", text="Branch ID")
tree1.heading("2", text="Branch Name")

load_all_branches()

middle = Frame(win,width=400,height=720,bg=bgcol2)
middle.pack(side=LEFT)

man_can = Canvas(middle,width=200,height=200,bd=0,
                        highlightthickness=0,bg=bgcol2)
man_can.place(x=100,y=50)
image2 = Image.open("../images/icons/Manager.png")
image2 = image2.resize((200,200),Image.Resampling.LANCZOS)
man_img = ImageTk.PhotoImage(image2,master=win)
man_can.create_image(0,0,anchor=NW,image=man_img)

mngid_label = Label(middle,text='Manager ID',
                            font=font1,fg='black',
                            bg=bgcol2)
mngid_label.place(x=50,y=275)

mngid_entry = Entry(middle,width=45)
mngid_entry.place(x=50,y=315)

mngname_label = Label(middle,text='Manager Name',
                            font=font1,fg='black',
                            bg=bgcol2)
mngname_label.place(x=50,y=345)

mngname_entry = Entry(middle,width=45)
mngname_entry.place(x=50,y=380)

mbrname_label = Label(middle,text='Branch Code',
                            font=font1,fg='black',
                            bg=bgcol2)
mbrname_label.place(x=50,y=405)

mbrname_entry = Entry(middle,width=45)
mbrname_entry.place(x=50,y=435)

madd_btn = Button(middle,image=add_image,width=50,height=50,bg=bgcol2,bd=0,
                        highlightthickness=0,command=addManager)
y1=475 #y cordinate for buttons
madd_btn.place(x=50,y=y1)

mdel_btn = Button(middle,image=del_image,width=50,height=50,bg=bgcol2,bd=0,
                        highlightthickness=0,command=deleteManager)
mdel_btn.place(x=125,y=y1)

mupd_btn = Button(middle,image=upd_image,width=50,height=50,bg=bgcol2,bd=0,
                        highlightthickness=0,command=updateManager)
mupd_btn.place(x=200,y=y1)

mres_btn = Button(middle,image=res_image,width=50,height=50,bg=bgcol2,bd=0,
                        highlightthickness=0,command=resetManger)
mres_btn.place(x=275,y=y1)

rig2 = Frame(middle,width=200,height=100,bg="steelblue")
rig2.place(x=25,y=535)

tree2 = ttk.Treeview(rig2, selectmode='browse',height=5)
tree2.pack(side='left')
#tree4.place(x=600,y=300)

vsb2 = ttk.Scrollbar(rig2, orient="vertical", command=tree2.yview)
vsb2.pack(side='right', fill='y')
#vsb4.pack(side='right',fill='y')

tree2.configure(yscrollcommand=vsb2.set)
tree2.bind('<ButtonRelease-1>', selectManager)

tree2["columns"] = ("1", "2","3")
tree2['show'] = 'headings'
tree2.column("1", width=100, anchor='c')
tree2.column("2", width=115, anchor='c')
tree2.column("3", width=115, anchor='c')
tree2.heading("1", text="ID")
tree2.heading("2", text="Name")
tree2.heading("3", text="Branch")

load_all_managers()

right = Frame(win,width=400,height=720,bg=bgcol3)
right.pack(side=RIGHT)

ref_btn = Button(right,image=ref_image,
                width=60,height=60,
                bg=bgcol3,bd=0,
                highlightthickness=0,command=refresh_func)
ref_btn.place(x=315,y=30)

ite_can = Canvas(right,width=200,height=200,bd=0,
                        highlightthickness=0,bg=bgcol3)
ite_can.place(x=100,y=50)
image3 = Image.open("../images/icons/Item.png")
image3 = image3.resize((200,200),Image.Resampling.LANCZOS)
ite_img = ImageTk.PhotoImage(image3,master=win)
ite_can.create_image(0,0,anchor=NW,image=ite_img)

itemnam_label = Label(right,text='Item Name',
                            font=font1,fg='black',
                            bg=bgcol3)
itemnam_label.place(x=50,y=275)

itemnam_entry = Entry(right,width=30)
itemnam_entry.place(x=50,y=315)

itemcost_label = Label(right,text='Cost',
                            font=font1,fg='black',
                            bg=bgcol3)
itemcost_label.place(x=50,y=345)

itemcost_entry = Entry(right,width=25)
itemcost_entry.place(x=135,y=350)

itemstoc_label = Label(right,text='Stock',
                            font=font1,fg='black',
                            bg=bgcol3)
itemstoc_label.place(x=50,y=380)

itemstoc_entry = Entry(right,width=25)
itemstoc_entry.place(x=135,y=385)

itemimg_label = Label(right,text='Image',   #put gallery image instead of icon
                            font=font1,fg='black',
                            bg=bgcol3)
itemimg_label.place(x=50,y=415)

itemimg_entry = Entry(right,width=25)
itemimg_entry.place(x=135,y=420)

y2 = 465

iadd_btn = Button(right,image=add_image,width=50,height=50,bg=bgcol3,bd=0,
                        highlightthickness=0,command=addItem)
iadd_btn.place(x=50,y=y2)

idel_btn = Button(right,image=del_image,width=50,height=50,bg=bgcol3,bd=0,
                        highlightthickness=0,command=deleteItem)
idel_btn.place(x=125,y=y2)

iupd_btn = Button(right,image=upd_image,width=50,height=50,bg=bgcol3,bd=0,
                        highlightthickness=0,command=update_item)
iupd_btn.place(x=200,y=y2)

ires_btn = Button(right,image=res_image,width=50,height=50,bg=bgcol3,bd=0,
                        highlightthickness=0,command=resetItem)
ires_btn.place(x=275,y=y2)

rig3 = Frame(right,width=200,height=100,bg="steelblue")
rig3.place(x=30,y=530)

tree3 = ttk.Treeview(rig3, selectmode='browse',height=5)
tree3.pack(side='left')
#tree4.place(x=600,y=300)

vsb3 = ttk.Scrollbar(rig3, orient="vertical", command=tree3.yview)
vsb3.pack(side='right', fill='y')
#vsb4.pack(side='right',fill='y')

tree3.configure(yscrollcommand=vsb3.set)
tree3.bind('<ButtonRelease-1>', selectItem)

tree3["columns"] = ("1", "2","3","4")
tree3['show'] = 'headings'
tree3.column("1", width=50, anchor='c')
tree3.column("2", width=100, anchor='c')
tree3.column("3", width=100, anchor='c')
tree3.column("4", width=50, anchor='c')
tree3.heading("1", text="ID")
tree3.heading("2", text="Name")
tree3.heading("3", text="Cost")
tree3.heading("4", text="Stock")

load_all_items()

win.geometry('1200x720+0+0')
win.resizable(False,False)

win.mainloop()
