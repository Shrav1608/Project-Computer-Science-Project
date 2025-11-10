import sqlite3 as sql3

class Database:

    def __init__(self):
        self.conn = sql3.connect('DB_FILE.db')
        self.c =  self.conn.cursor()
    
    def select_all_branches(self):
        self.sql_statement = 'SELECT * FROM Branches'
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def populaterecvc3(self):
        self.sql_statement = 'select S.OSID,I.INAME,B.BLocation,O.Qnty,S.OSDATE from Order_Stat S,Orders O,Items I,Branches B where B.BID=O.BID and S.OSID=O.OID and O.IID=I.IID and S.OSTATUS=2 order by S.OSDATE DESC;'
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def insertorder(self,inc_iid,inc_bid,inc_qnty,inc_odate):   #insert order (place order) from manager
        self.sql_statement = "INSERT INTO Orders (IID,BID,Qnty,ODate) values (?,?,?,?)"
        self.c.execute(self.sql_statement,(inc_iid,inc_bid,inc_qnty,inc_odate))
        self.conn.commit()

    def afterorder(self,qnty,iid):  #after ordering reduce the number of stock
        self.sql_statement = "update Items set ISTOCK=ISTOCK-"+str(qnty)+" where iid="+str(iid)
        #print(self.sql_statement)
        self.c.execute(self.sql_statement)
        self.conn.commit()

    def populaterecv3_one(self,brid):   #get list of items which has been recieveid by one particular id
        self.sql_statement = 'select S.OSID,I.INAME,O.Qnty,S.OSDATE from Order_Stat S,Orders O,Items I where S.OSID=O.OID and O.IID=I.IID and OSTATUS=2 and O.BID='+brid+' order by S.OSDATE desc'
        #print(self.sql_statement)
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def populatedisp3(self): # get list of items dispatched to all branches
        self.sql_statement = 'select S.OSID,I.INAME,B.BLocation,O.Qnty,S.OSDATE from Order_Stat S,Orders O,Items I,Branches B where B.BID=O.BID and S.OSID=O.OID and O.IID=I.IID and S.OSTATUS=1 and S.OSID not in (select OSID from Order_Stat where OSTATUS=2) order by S.OSDATE desc'
        #print('Testing backend')
        self.res = self.c.execute(self.sql_statement)
        return self.res
        #still in pending which is not in 2

    def populatedisp3_one(self,brid):   #get list of items which has been dispatched to one particular id
        self.sql_statement = 'select S.OSID,I.INAME,O.Qnty,S.OSDATE from Order_Stat S,Orders O,Items I,Branches B where B.BID=O.BID and S.OSID=O.OID and O.IID=I.IID and S.OSTATUS=1 and S.OSID not in (select OSID from Order_Stat where OSTATUS=2) and O.BID='+brid+' order by S.OSDATE desc'
        #self.sql_statement = 'select S.OSID,I.INAME,O.Qnty,S.OSDATE from Order_Stat S,Orders O,Items I where S.OSID=O.OID and O.IID=I.IID and OSTATUS=1 and O.BID='+brid
        print(self.sql_statement)
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def populatecanc3(self):    # get list of items cancelled to all branches
        self.sql_statement = 'select S.OSID,I.INAME,B.BLocation,O.Qnty,S.OSDATE from Order_Stat S,Orders O,Items I,Branches B where B.BID=O.BID and S.OSID=O.OID and O.IID=I.IID and S.OSTATUS=0 order by S.OSDATE desc;'
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def populatecanc3_one(self,brid):   #get list of items which has been cancelled to one particular id
        self.sql_statement = 'select S.OSID,I.INAME,O.Qnty,S.OSDATE from Order_Stat S,Orders O,Items I where S.OSID=O.OID and O.IID=I.IID and S.OSTATUS=0 and O.BID='+brid+' order by S.OSDATE desc'
        print(self.sql_statement)
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def populateorde3_one(self,brid):   #get list of orders by one particular id
        self.sql_statement = 'select O.OID,I.INAME,O.Qnty,O.ODate from Orders O,Items I where O.OID not in (select OSID from Order_Stat) and I.IID==O.IID and O.bid='+brid+' order by O.ODATE desc'
        self.res = self.c.execute(self.sql_statement)
        return self.res
    
    def populateorde3(self):    #get list of orders by all branches
        self.sql_statement = 'select O.OID,I.INAME,B.BLocation,O.Qnty,O.ODate from Orders O,Items I,Branches B where O.OID not in (select OSID from Order_Stat) and I.IID==O.IID and B.BID=O.BID order by O.ODATE desc;'
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def populateordd3_one(self,brid):   #get list of ordered by one particular id
        self.sql_statement = "select O.OID,I.INAME,O.Qnty,O.ODate from Orders O,Order_Stat S,Items I where S.OSID=O.OID and I.IID=O.IID and O.BID="+brid+' order by O.ODATE desc'
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def itemstat(self): # data to generate statistics of item
        self.sql_statement = "select I.INAME,sum(O.Qnty) AS SALES from Orders O,Items I WHERE I.IID=O.IID group by I.IID;"
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def branchstat(self):   # data to generate statistics of branches
        self.sql_statement = "select B.BLocation,sum(O.Qnty) AS SALES from Orders O,Branches B WHERE B.BID=O.BID group by O.BID;"
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def getlistofitems(self):   # gets complete details of all items in db used by manager
        self.sql_statement = "select * from Items"
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def getmandet(self,mid):    # gets details of particular manager
        self.sql_statement = "select M.MNAME,M.BID,B.BLocation from Managers M,Branches B where M.MID='"+mid+"' and B.BID=M.BID"
        #print(self.sql_statement)
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def user_check(self,userid,password):   # used for login authentication
        self.sql_statement = "select * from Users where UID='"+userid+"' and UPASS='"+password+"'"
        #print(self.sql_statement)
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def select_all_managers(self):  # gets complete details of all managers in db
        self.sql_statement = 'select M.MID,M.MNAME,B.BLocation,B.BID from Managers M,Branches B WHERE B.BID=M.BID'
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def select_all_items(self): # gets complete details of all items in db - used by admin
        self.sql_statement = 'SELECT * FROM Items'
        self.res = self.c.execute(self.sql_statement)
        return self.res

    def insert_branch(self,brname): #add a new branch
        #self.brname = brname
        sql = "insert into Branches(BLocation) values (?)"
        self.c.execute(sql,(brname,))
        self.conn.commit()

    def insert_manager(self,mngid,mngname,mngbranch):   #add a new manager
        sql = "insert into Managers(MID,MNAME,BID) values (?,?,?)"
        self.c.execute(sql,(mngid,mngname,mngbranch))
        self.conn.commit()

    def delete_branch(self,brid):   # delete a branch
        sql = "delete from Branches where bid="+str(brid)
        self.c.execute(sql)
        self.conn.commit()

    def update_manager(self,mngid,mngname,mngbr):   # update the manager
        sql = "update Managers set MNAME = '"+mngname+"',BID = "+mngbr+" where MID = '"+mngid+"'"
        self.c.execute(sql)
        self.conn.commit()

    def delete_manager(self,mid):   # delete a manager
        sql = "delete from Managers where MID='"+str(mid)+"'"
        self.c.execute(sql)
        self.conn.commit()

    def insert_item(self,name,cost,istock,image):   # add a new item
        sql = "insert into Items(INAME,ICOST,ISTOCK,IIMAGE) values (?,?,?,?)"
        self.c.execute(sql,(name,cost,istock,image))
        self.conn.commit()

    def delete_item(self,iid):  # delete a item
        sql = "delete from Items where IID="+str(iid)
        self.c.execute(sql)
        self.conn.commit()

    def updrecvfromman(self,oid,odate): # to update dispatched item to recieved from manager side
        sql = 'insert into Order_Stat(OSID,OSDATE,OSTATUS) values (?,?,?)'
        self.c.execute(sql,(oid,odate,2))
        self.conn.commit()

    def updostat4admin(self,oid,odate,ostat):   # cancel or dispatch the order from admin
        sql = 'insert into Order_Stat(OSID,OSDATE,OSTATUS) values (?,?,?)'
        self.c.execute(sql,(oid,odate,ostat))
        self.conn.commit()

    def update_branch(self,brid,brname):    # update the details from branch
        sql = "update Branches set BLocation = '"+brname+"' where BID = "+str(brid)
        self.c.execute(sql)
        self.conn.commit()

    def update_item(self,iid,iname,icost,istock,iimage):    # update the details from item
        sql = "update Items set INAME='"+iname+"',ICOST="+str(icost)+",ISTOCK="+str(istock)+",IIMAGE='"+iimage+"' where IID = "+str(iid)
        print(sql)
        self.c.execute(sql)
        self.conn.commit()

    def getocdrstat(self):  # get ordered cancelled dispatched recieved statistics graph
        sql = """SELECT ODATE AS OSDATE,'Ordered' AS OSTATUS,count(OID) AS NUMCOUNT from Orders group by odate
                    union
                    SELECT osdate,
                    CASE WHEN ostatus=0 THEN "Cancelled"
                    WHEN ostatus=1 THEN "Dispatched"
                    ELSE "Recieved"
                    END AS OSTATUS,count(osid) AS NUMCOUNT
                    FROM Order_Stat group by osdate,ostatus order by odate asc"""
        self.res = self.c.execute(sql)
        l = []
        for i in self.res:
            l.append(i)
        return l

    '''def getibrstat(self):
        sql = 'select i.INAME,b.BLocation,sum(o.qnty) as purch from orders o,Items i,Branches b where i.iid=o.iid and o.bid=b.bid group by o.iid,o.bid order by o.iid'
        self.res = self.c.execute(sql)
        l = []
        for i in self.res:
            l.append(i)
        return l'''

    def getstid(self,iid):  #get ordered cancelled dispatched recieved status of an item
        s1 = "select 'Ordered' as OSTATUS,odate from orders where oid = "+iid
        s2 = """ union
                select 
                CASE WHEN ostatus=0 THEN 'Cancelled'
                WHEN ostatus=1 THEN 'Dispatched'
                ELSE 'Recieved'"""
        s3="END AS OSTATUS,osdate from Order_Stat where osid="+iid
        sql = s1+s2+s3
        self.res = self.c.execute(sql)
        l = []
        for i in self.res:
            l.append(i)
        return l

    def add_man_user(self,uid): #add new manager user
        sql = 'insert into Users(UID,UPASS,UTYPE) values (?,?,?)'
        self.c.execute(sql,(uid,'1234',0))
        self.conn.commit()
    
    def del_man_user(self,uid): # delete manager user
        sql = "delete from Users where UID='"+uid+"'"
        self.c.execute(sql)
        self.conn.commit()

    def updoncancel(self,iname,qnty):
        self.sql_statement = "update Items set ISTOCK=ISTOCK+"+qnty+" where INAME='"+iname+"'"
        #print(self.sql_statement)
        self.c.execute(self.sql_statement)
        self.conn.commit()
    
