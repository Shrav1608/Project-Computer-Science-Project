from tkinter import *
from tkinter import ttk
import tkinter.messagebox
from PIL import Image,ImageTk
from Backend import Database
from pandas import DataFrame
import pandas
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import os
import sys

win = Tk()
win.title('Statistics')
#tk.Tk.iconbitmap(self, default="clienticon.ico")
font1 = ('arial 18 bold')

db = Database()

isitadmin = False
userid = ''

'''def intfromadmin():
    print('I had been instructed')
    global isitadmin
    isitadmin = True'''

bgcol = 'orange'

cont = Frame(win,width=1200,height=720,bg=bgcol)
cont.pack(side='left')
'''
Items - each item sales - bar graph
Branchs - each branch sales - bar graph
Branch Item - each branch each item  - line graph
Orders - orders per day - line graph
Order_status *
'''

bar1 = bar2 = bar3 = None

def showitemstat():
    global bar1,bar2,bar3
    if bar2!=None:
        bar2.get_tk_widget().destroy()
    cdrs1 = db.itemstat()
    item1 = []
    item1val = []

    for cdr in cdrs1:
        item1.append(cdr[0])
        item1val.append(cdr[1])

    Data1 = {'Items':item1,
            'Sales': item1val
        }

    df1 = DataFrame(Data1, columns= ['Items', 'Sales'])
    df1 = df1[['Items', 'Sales']].groupby('Items').sum()  

    figure1 = plt.Figure(figsize=(9,5), dpi=100)
    ax1 = figure1.add_subplot(111)
    bar1 = FigureCanvasTkAgg(figure1, win)
    #bar1.get_tk_widget().pack(side='left', fill='both')
    bar1.get_tk_widget().place(x=175,y=50)
    df1.plot(kind='bar', legend=True, ax=ax1)
    for tick in ax1.get_xticklabels():
        tick.set_rotation(0)
    ax1.set_title('Item Sales')

    item_btn.configure(bg='lightblue')
    bran_btn.configure(bg='white')
    ord_btn.configure(bg='white')

def showbranchstat():
    global bar1,bar2,bar3,bar4
    if bar1!=None:
        bar1.get_tk_widget().destroy()
    cdrs2 = db.branchstat()
    branch1 = []
    branch1val = []

    for cdr in cdrs2:
        branch1.append(cdr[0])
        branch1val.append(cdr[1])

    Data2 = {'Branches':branch1,
            'Sales': branch1val
        }

    df2 = DataFrame(Data2, columns= ['Branches', 'Sales'])
    df2 = df2[['Branches', 'Sales']].groupby('Branches').sum()  

    figure2 = plt.Figure(figsize=(9,5), dpi=100)
    ax2 = figure2.add_subplot(111)
    bar2 = FigureCanvasTkAgg(figure2, win)
    bar2.get_tk_widget().place(x=175,y=50)
    df2.plot(kind='bar', legend=True, ax=ax2)
    for tick in ax2.get_xticklabels():
        tick.set_rotation(0)
    ax2.set_title('Branch Sales')

    item_btn.configure(bg='white')
    bran_btn.configure(bg='lightblue')
    ord_btn.configure(bg='white')

def test_purp():

    stats = db.getocdrstat()
    
    ind1 = []
    d={'Dispatched':[],
    'Ordered':[],
    'Cancelled':[],
    'Recieved':[]}
    
    for stat in stats:
        if stat[0] not in ind1:
            ind1.append(stat[0])

    dumi = {'Dispatched':0,
    'Ordered':0,
    'Cancelled':0,
    'Recieved':0}

    overall = {}

    for j in ind1:
        overall[j]=dict(dumi)

    for i in stats:
        overall[i[0]][i[1]]=i[2]

    #print(overall)
    for date in overall:
        for i in ['Dispatched','Ordered','Cancelled','Recieved']:
            d[i].append(overall[date][i])

    figure3 = plt.Figure(figsize=(9,5), dpi=100)
    a = figure3.add_subplot(111)
    a.plot(ind1,d['Dispatched'],'red')
    a.plot(ind1,d['Ordered'],'blue')
    a.plot(ind1,d['Cancelled'],'yellow')
    a.plot(ind1,d['Recieved'],'green')
    li = ['Dispatched','Ordered','Cancelled','Recieved']
    co = ['red','blue','yellow','green']
    a.legend(li)
    for tick in a.get_xticklabels():
        tick.set_rotation(15)
    bar3 = FigureCanvasTkAgg(figure3, win)
    bar3.get_tk_widget().place(x=175,y=50)

    a.set_title('Order Status Stats')
    a.set_xlabel('Dates')
    a.set_ylabel('No of Orders')

    item_btn.configure(bg='white')
    bran_btn.configure(bg='white')
    ord_btn.configure(bg='lightblue')


item_btn = Button(cont,text='Items',width=15,height=3,bg='white',bd=1,
                        highlightthickness=1,fg='black',command=showitemstat)
item_btn.place(x=355,y=585)

bran_btn = Button(cont,text='Branches',width=15,height=3,bg='white',bd=1,
                        highlightthickness=1,fg='black',command=showbranchstat)
bran_btn.place(x=555,y=585)

'''brait_btn = Button(cont,text='Items/Branches',width=15,height=3,bg='white',bd=1,
                        highlightthickness=1,fg='black')
brait_btn.place(x=700,y=585)'''

ord_btn = Button(cont,text='Orders',width=15,height=3,bg='white',bd=1,
                        highlightthickness=1,fg='black',command=test_purp)
ord_btn.place(x=755,y=585)

icons_path = '../images/icons/'

gob_image = PhotoImage(file=icons_path+'Home.png')

def gohome():
    win.destroy()
    if isitadmin:
        os.system('python Admin_Home.py')
    else:
        os.system('python Manager_Home.py '+userid)

gob_btn = Button(cont,image=gob_image,width=60,height=60,bg='orange',bd=0,
                  highlightthickness=0,command=gohome)
gob_btn.place(x=15,y=15)

win.geometry('1200x720+0+0')
win.resizable(False,False)

def setusertype():
    global isitadmin,userid
    if sys.argv[2]=='True':
        isitadmin=True
        userid=sys.argv[1]
    else:
        userid=sys.argv[1]
    showitemstat()

setusertype()
win.mainloop()
