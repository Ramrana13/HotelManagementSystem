from tkinter import*
from PIL import Image,ImageTk
from tkinter import ttk
import random
import mysql.connector
from tkinter import messagebox
from time import strftime
from datetime import datetime


class Roombooking:
    def __init__(self,root):
        self.root=root
        self.root.title("HOTEL MANAGEMENT SYSTEM")
        self.root.geometry("1295x550+230+220")

    # =======================Variables=============================
        self.var_contact=StringVar()
        self.var_checkin=StringVar()
        self.var_checkout=StringVar()
        self.var_roomtype=StringVar()
        self.var_roomavailable=StringVar()
        self.var_meal=StringVar()
        self.var_noofdays=StringVar()
        self.var_paidtax=StringVar()
        self.var_actualtotal=StringVar()
        self.var_total=StringVar()

    # ========================TITLE=================================
        lbl_title=Label(self.root,text="ROOM BOOKING DETAILS",font=("times new roman",15,"bold"),bg="black",fg="gold",bd=4,relief=RIDGE)
        lbl_title.place(x=0,y=0,width=1295,height=50)

    # ==============================LOGO=======================================
        img2=Image.open(r"C:\Users\Ram Rana\Desktop\hotel images\logohotel.png")
        img2=img2.resize((100,40),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)                        

        lbling=Label(self.root,image=self.photoimg2,bd=0,relief=RIDGE)
        lbling.place(x=5,y=2,width=140,height=40)

    # ==========================LABEL FRAME====================================
        labelframeleft=LabelFrame(self.root,bd=2,relief=RIDGE,text="Room Booking Details",font=("times new roman",18,"bold"),padx=2)
        labelframeleft.place(x=5,y=50,width=425,height=490)

    # =========================Labels and entrys=================================
    #customer contact
        lbl_cust_contact=Label(labelframeleft,text="Customer Contact:",font=("arial",12,"bold"),padx=2,pady=6)
        lbl_cust_contact.grid(row=0,column=0,sticky=W)

        entry_contact=ttk.Entry(labelframeleft,textvariable=self.var_contact,width=20,font=("arial",13,"bold"))
        entry_contact.grid(row=0,column=1,sticky=W)

    # fetch data button
        btnFetchData=Button(labelframeleft,command=self.fetch_contact,text="Fetch Data",font=("arial",10,"bold"),bg="black",fg="gold",width=8,padx=1)
        btnFetchData.place(x=347,y=4)

    #check_in date
        check_in_date=Label(labelframeleft,text="Check_In Date:",font=("arial",12,"bold"),padx=2,pady=6)
        check_in_date.grid(row=1,column=0,sticky=W)

        txtcheck_in_date=ttk.Entry(labelframeleft,textvariable=self.var_checkin,width=29,font=("arial",13,"bold"))
        txtcheck_in_date.grid(row=1,column=1)

    #check_out date
        lbl_check_out=Label(labelframeleft,text="Check_Out Date:",font=("arial",12,"bold"),padx=2,pady=6)
        lbl_check_out.grid(row=2,column=0,sticky=W)

        txt_check_out=ttk.Entry(labelframeleft,textvariable=self.var_checkout,width=29,font=("arial",13,"bold"))
        txt_check_out.grid(row=2,column=1)

    #Room Type
        lbl_roomtype=Label(labelframeleft,text="Room Type:",font=("arial",12,"bold"),padx=2,pady=6)
        lbl_roomtype.grid(row=3,column=0,sticky=W)

        combo_roomtype=ttk.Combobox(labelframeleft,textvariable=self.var_roomtype,width=29,font=("arial",13,"bold"),state="readonly")
        combo_roomtype["value"]=("SINGLE","DOUBLE","LUXARY")
        combo_roomtype.current(0)
        combo_roomtype.grid(row=3,column=1)

    # Avaialable Room
        lblroomavailable=Label(labelframeleft,text="Available Room:",font=("arial",12,"bold"),padx=2,pady=6)
        lblroomavailable.grid(row=4,column=0,sticky=W)

        txtroomavailable=ttk.Entry(labelframeleft,textvariable=self.var_roomavailable,width=29,font=("arial",13,"bold"))
        txtroomavailable.grid(row=4,column=1)

    # Meal
        lblMeal=Label(labelframeleft,text="Meal:",font=("arial",12,"bold"),padx=2,pady=6)
        lblMeal.grid(row=5,column=0,sticky=W)

        txtMeal=ttk.Entry(labelframeleft,textvariable=self.var_meal,width=29,font=("arial",13,"bold"))
        txtMeal.grid(row=5,column=1)

    # No. of Days
        lblNoOfDays=Label(labelframeleft,text="No. Of Days:",font=("arial",12,"bold"),padx=2,pady=6)
        lblNoOfDays.grid(row=6,column=0,sticky=W)

        txtNoOfDays=ttk.Entry(labelframeleft,textvariable=self.var_noofdays,width=29,font=("arial",13,"bold"))
        txtNoOfDays.grid(row=6,column=1)

    # Paid Tax
        lblNoOfDays=Label(labelframeleft,text="Paid Tax:",font=("arial",12,"bold"),padx=2,pady=6)
        lblNoOfDays.grid(row=7,column=0,sticky=W)

        txtNoOfDays=ttk.Entry(labelframeleft,textvariable=self.var_paidtax,width=29,font=("arial",13,"bold"))
        txtNoOfDays.grid(row=7,column=1)

    # Sub Total
        lblNoOfDays=Label(labelframeleft,text="Sub Total:",font=("arial",12,"bold"),padx=2,pady=6)
        lblNoOfDays.grid(row=8,column=0,sticky=W)

        txtMeal=ttk.Entry(labelframeleft,textvariable=self.var_actualtotal,width=29,font=("arial",13,"bold"))
        txtMeal.grid(row=8,column=1)

    # Total Cost
        lblIdNumber=Label(labelframeleft,text="Total Cost:",font=("arial",12,"bold"),padx=2,pady=6)
        lblIdNumber.grid(row=9,column=0,sticky=W)

        txtIdNumber=ttk.Entry(labelframeleft,textvariable=self.var_total,width=29,font=("arial",13,"bold"))
        txtIdNumber.grid(row=9,column=1)
    # bill button
        btnBill=Button(labelframeleft,text="BILL",command=self.total,font=("arial",11,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnBill.grid(row=10,column=0,padx=1,sticky=W)



    #    ==========================BUTTONS===============================================
        btn_frame=Frame(labelframeleft,bd=2,relief=RIDGE)
        btn_frame.place(x=0,y=400,width=412,height=40)

        btnAdd=Button(btn_frame,text="ADD",command=self.add_data,font=("arial",12,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnAdd.grid(row=0,column=0)
        
        btnUpdate=Button(btn_frame,text="UPDATE",command=self.update,font=("arial",12,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnUpdate.grid(row=0,column=1)
         
        btnDelete=Button(btn_frame,text="DELETE",command=self.Delete,font=("arial",12,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnDelete.grid(row=0,column=2)

        btnReset=Button(btn_frame,text="RESET",command=self.reset,font=("arial",12,"bold"),bg="black",fg="gold",width=9,padx=1)
        btnReset.grid(row=0,column=3)


    # ==========================Right side image=============================
        img3=Image.open(r"C:\Users\Ram Rana\Desktop\hotel images\bed.jpg")
        img3=img3.resize((520,250),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)                        

        lbling=Label(self.root,image=self.photoimg3,bd=0,relief=RIDGE)
        lbling.place(x=760,y=55,width=520,height=250)

    # ==========================LABEL FRAME====================================
        Table_frame=LabelFrame(self.root,bd=2,relief=RIDGE,text="View Details And Search System",font=("times new roman",18,"bold"),padx=2)
        Table_frame.place(x=435,y=280,width=860,height=260)

        
        lblSearchBy=Label(Table_frame,text="Search By:",font=("arial",12,"bold"),bg="red",fg="white")
        lblSearchBy.grid(row=0,column=0,sticky=W,padx=2)

        self.search_var=StringVar()
        combo_search=ttk.Combobox(Table_frame,textvariable=self.search_var,width=24,font=("arial",13,"bold"),state="readonly")
        combo_search["value"]=("Contact","RoomAvailable")
        combo_search.current(0)
        combo_search.grid(row=0,column=1,padx=2)

        self.txt_search=StringVar()
        txtSearch=ttk.Entry(Table_frame,textvariable=self.txt_search,width=24,font=("arial",13,"bold"))
        txtSearch.grid(row=0,column=2,padx=2)

        btnSearch=Button(Table_frame,text="SEARCH",command=self.search,font=("arial",12,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnSearch.grid(row=0,column=3,padx=1)

        btnShow=Button(Table_frame,text="SHOW ALL",command=self.fetch_data,font=("arial",12,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnShow.grid(row=0,column=4,padx=1)

    # ============================Show Data Table=====================================================
        detail_frame=Frame(Table_frame,bd=2,relief=RIDGE)
        detail_frame.place(x=0,y=50,width=860,height=180)

        scroll_x=ttk.Scrollbar(detail_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(detail_frame,orient=VERTICAL)

        self.room_table=ttk.Treeview(detail_frame,columns=("Contact","CheckIn","CheckOut","RoomType","RoomAvailable","Meal","NoOfDays"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)

        self.room_table.heading("Contact",text="Contact")
        self.room_table.heading("CheckIn",text="Check-In")
        self.room_table.heading("CheckOut",text="Check-Out")
        self.room_table.heading("RoomType",text="Room Type")
        self.room_table.heading("RoomAvailable",text="Room Available")
        self.room_table.heading("Meal",text="Meal")
        self.room_table.heading("NoOfDays",text="NoOfDays")

        self.room_table["show"]="headings"

        self.room_table.column("Contact",width=100)
        self.room_table.column("CheckIn",width=100)
        self.room_table.column("CheckOut",width=100)
        self.room_table.column("RoomType",width=100)
        self.room_table.column("RoomAvailable",width=100)
        self.room_table.column("Meal",width=100)
        self.room_table.column("NoOfDays",width=100)
        self.room_table.pack(fill=BOTH,expand=1)

        self.room_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()

    # ADD DATA
    def add_data(self):
        if self.var_contact.get()=="" or self.var_checkin.get()=="":
            messagebox.showerror("Error","All fields are Required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into room values(%s,%s,%s,%s,%s,%s,%s)",(
                                                                                    self.var_contact.get(),
                                                                                    self.var_checkin.get(),
                                                                                    self.var_checkout.get(),
                                                                                    self.var_roomtype.get(),
                                                                                    self.var_roomavailable.get(),
                                                                                    self.var_meal.get(),
                                                                                    self.var_noofdays.get()
                                                                                    ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("SUCCESS","Room Booked",parent=self.root)
            except Exception as es:
                messagebox.showwarning("Warning",f"Some thing Went wrong:{str(es)}",parent=self.root)
    
    # FETCH DATA
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from room")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.room_table.delete(*self.room_table.get_children())
            for i in rows:
                self.room_table.insert("",END,values=i)
            conn.commit()
        conn.close()
    
    # get_cursor
    def get_cursor(self,event=""):
        cursor_row=self.room_table.focus()
        content=self.room_table.item(cursor_row)
        row=content["values"]
        self.var_contact.set(row[0])
        self.var_checkin.set(row[1])
        self.var_checkout.set(row[2])
        self.var_roomtype.set(row[3])
        self.var_roomavailable.set(row[4])
        self.var_meal.set(row[5])
        self.var_noofdays.set(row[6])

    # UPDATE FUNCTION
    def update(self):
        if self.var_contact.get()=="":
            messagebox.showerror("Error!","Please enter mobile number",parent=self.root)
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
            my_cursor=conn.cursor()
            my_cursor.execute("update room set CheckIn=%s,CheckOut=%s,RoomType=%s,RoomAvailable=%s,Meal=%s,NoOfDays=%s where Contact=%s",(                                                                                    
                                                                                                    self.var_checkin.get(),
                                                                                                    self.var_checkout.get(),
                                                                                                    self.var_roomtype.get(),
                                                                                                    self.var_roomavailable.get(),
                                                                                                    self.var_meal.get(),
                                                                                                    self.var_noofdays.get(),
                                                                                                    self.var_contact.get()
                                                                                                    ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("UPDATE!","Room details has been updated successfully",parent=self.root)
    
    # DELETE FUNCTION
    def Delete(self):
        Delete=messagebox.askyesno("Hotel Management System","Do you want to delete this Room Booking",parent=self.root)
        if Delete>0:
            conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
            my_cursor=conn.cursor()
            query="delete from room where Contact=%s"
            value=(self.var_contact.get(),)
            my_cursor.execute(query,value)
        else:
            if not Delete:
                return
        conn.commit()
        self.fetch_data()
        conn.close()

    # RESET FUNCTION
    def reset(self):
        self.var_contact.set("")
        self.var_checkin.set("")
        self.var_checkout.set("")
        self.var_roomtype.set("")
        self.var_roomavailable.set("")
        self.var_meal.set("")
        self.var_noofdays.set("")
        self.var_paidtax.set("")
        self.var_actualtotal.set("")
        self.var_total.set("")

    # =======================ALL DATA FETCH====================================

    def fetch_contact(self):
        if self.var_contact.get()=="":
            messagebox.showerror("Error","Please Enter Contact Number",parent=self.root)
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
            my_cursor=conn.cursor()
            query=("select Name from customer where Mobile=%s")
            value=(self.var_contact.get(),)
            my_cursor.execute(query,value)
            row=my_cursor.fetchone()

            if row==None:
                messagebox.showerror("Error","This no. not found",parent=self.root)
            else:
                conn.commit()
                conn.close()

                showDataFrame=Frame(self.root,bd=4,relief=RIDGE,padx=2)
                showDataFrame.place(x=455,y=55,width=300,height=180)

                lblName=Label(showDataFrame,text="Name:",font=("arial",12,"bold"))
                lblName.place(x=0,y=0)
                lbl=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=0)

                conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
                my_cursor=conn.cursor()
                query=("select Gender from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()

                lblGender=Label(showDataFrame,text="Gender:",font=("arial",12,"bold"))
                lblGender.place(x=0,y=30)
                lbl2=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl2.place(x=90,y=30)

                conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
                my_cursor=conn.cursor()
                query=("select Email from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()

                lblEmail=Label(showDataFrame,text="Email:",font=("arial",12,"bold"))
                lblEmail.place(x=0,y=60)
                lbl3=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl3.place(x=90,y=60)

                conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
                my_cursor=conn.cursor()
                query=("select Nationality from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()

                lblnation=Label(showDataFrame,text="Nationality:",font=("arial",12,"bold"))
                lblnation.place(x=0,y=90)
                lbl4=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl4.place(x=90,y=90)

                conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
                my_cursor=conn.cursor()
                query=("select Address from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()

                lblAdd=Label(showDataFrame,text="Address:",font=("arial",12,"bold"))
                lblAdd.place(x=0,y=120)
                lbl5=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl5.place(x=90,y=120)
    # search System
    def search(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from room where "+str(self.search_var.get())+" LIKE '%"+str(self.txt_search.get())+"%'")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.room_table.delete(*self.room_table.get_children())
            for i in rows:
                self.room_table.insert("",END,values=i)
            conn.commit()
        conn.close()

    def total(self):
        indate=self.var_checkin.get()
        outdate=self.var_checkout.get()
        indate=datetime.strptime(indate,"%d/%m/%Y")
        outdate=datetime.strptime(outdate,"%d/%m/%Y")
        self.var_noofdays.set(abs(outdate-indate).days)
     
        if (self.var_meal.get()=="breakfast" and self.var_roomtype.get()=="LUXARY"):
            q1=float(300)
            q2=float(7000)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3+q4)
            tax="Rs."+str("%.2f"%((q5)*0.5))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.5)))
            self.var_paidtax.set(tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)

        elif (self.var_meal.get()=="Lunch" and self.var_roomtype.get()=="SINGLE"):
            q1=float(300)
            q2=float(7000)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3+q4)
            tax="Rs."+str("%.2f"%((q5)*0.5))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.5)))
            self.var_paidtax.set(tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
        



if __name__=="__main__":
    root=Tk()
    obj=Roombooking(root)
    root.mainloop()
    