from tkinter import *
from Backend import Database
from tkinter import ttk
import tkinter.messagebox
import os

class Application:

    db = Database()

    def login_clic(self):
        self.uname = self.login_entry.get()
        self.uname = str(self.uname).upper()
        self.upass = self.pass_entry.get()
        self.logi = list(self.db.user_check(self.uname,self.upass))
        #print(self.logi)
        if(len(self.logi)):
            self.master.destroy()
            if self.logi[0][2]:
                os.system('python Admin_Home.py')
            else:
                os.system('python Manager_Home.py '+self.uname)
        else:
            tkinter.messagebox.showwarning("Warning","Incorrect ID/Password")


    def __init__(self,master):
        
        self.master = master
        
        self.main_frame = Frame(master,width=400,height=300,bg="lightblue")
        self.main_frame.pack(side=TOP)
        
        self.user_img = PhotoImage(file='../images/icons/user.png')

        self.login_label = Label(self.main_frame,image = self.user_img,
                                 font =('arial 18 bold'),fg='black',
                                 bg='lightblue',width=40,height=40)
        self.login_label.place(x=75,y=75)
        
        self.login_entry = Entry(self.main_frame,width=30)
        self.login_entry.place(x=135,y=85)
        
        self.pass_img = PhotoImage(file='../images/icons/pass.png')

        self.pass_label = Label(self.main_frame,image=self.pass_img,
                                 font =('arial 18 bold'),fg='black',
                                 bg='lightblue',width=40,height=40)
        self.pass_label.place(x=75,y=150)
        
        self.pass_entry = Entry(self.main_frame,width=30)
        self.pass_entry.place(x=135,y=165)

        self.icons_path = '../images/icons/'
        self.logi_image = PhotoImage(file=self.icons_path+'Login.png')
        
        self.submit = Button(self.main_frame,image=self.logi_image,
                             width=250,height=25,bg="lightblue",
                             bd=0,highlightthickness=0,
                             command=self.login_clic)
        self.submit.place(x=75,y=225)      
        
root = Tk()
b=Application(root)

#root.geometry("1200x720+0+0")
root.title('Inventory Guru')
root.resizable(False,False)

root.mainloop()
