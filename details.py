from tkinter import*
from PIL import Image,ImageTk
from tkinter import ttk
import random
import mysql.connector
from tkinter import messagebox
from time import strftime
from datetime import datetime


class DetailsRoom:
    def __init__(self,root):
        self.root=root
        self.root.title("HOTEL MANAGEMENT SYSTEM")
        self.root.geometry("1295x550+230+220")

    # ========================TITLE=================================
        lbl_title=Label(self.root,text="ROOM ADDING DEPARTMENT",font=("times new roman",15,"bold"),bg="black",fg="gold",bd=4,relief=RIDGE)
        lbl_title.place(x=0,y=0,width=1295,height=50)

    # ==============================LOGO=======================================
        img2=Image.open(r"C:\Users\Ram Rana\Desktop\hotel images\logohotel.png")
        img2=img2.resize((100,40),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)                        

        lbling=Label(self.root,image=self.photoimg2,bd=0,relief=RIDGE)
        lbling.place(x=5,y=2,width=140,height=40)

    # ==========================LABEL FRAME====================================
        labelframeleft=LabelFrame(self.root,bd=2,relief=RIDGE,text="New Rooms Add",font=("times new roman",18,"bold"),padx=2)
        labelframeleft.place(x=5,y=50,width=540,height=350)

    # =========================Labels and entrys=================================
    # Floor
        lbl_floor=Label(labelframeleft,text="Floor:",font=("arial",12,"bold"),padx=2,pady=6)
        lbl_floor.grid(row=0,column=0,sticky=W)

        self.var_floor=StringVar()
        entry_floor=ttk.Entry(labelframeleft,textvariable=self.var_floor,width=20,font=("arial",13,"bold"))
        entry_floor.grid(row=0,column=1,sticky=W)

    # Room No.
        lbl_RoomNo=Label(labelframeleft,text="Room No.:",font=("arial",12,"bold"),padx=2,pady=6)
        lbl_RoomNo.grid(row=1,column=0,sticky=W)

        self.var_RoomNo=StringVar()
        entry_RoomNo=ttk.Entry(labelframeleft,textvariable=self.var_RoomNo,width=20,font=("arial",13,"bold"))
        entry_RoomNo.grid(row=1,column=1,sticky=W)

    # Room Type
        lbl_RoomType=Label(labelframeleft,text="Room Type:",font=("arial",12,"bold"),padx=2,pady=6)
        lbl_RoomType.grid(row=2,column=0,sticky=W)

        self.var_RoomType=StringVar()
        entry_RoomType=ttk.Entry(labelframeleft,textvariable=self.var_RoomType,width=20,font=("arial",13,"bold"))
        entry_RoomType.grid(row=2,column=1,sticky=W)

    #    ==========================BUTTONS===============================================
        btn_frame=Frame(labelframeleft,bd=2,relief=RIDGE)
        btn_frame.place(x=0,y=200,width=412,height=40)

        btnAdd=Button(btn_frame,text="ADD",command=self.add_data,font=("arial",12,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnAdd.grid(row=0,column=0,padx=1)
        
        btnUpdate=Button(btn_frame,text="UPDATE",command=self.update,font=("arial",12,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnUpdate.grid(row=0,column=1,padx=1)
         
        btnDelete=Button(btn_frame,text="DELETE",command=self.Delete,font=("arial",12,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnDelete.grid(row=0,column=2,padx=1)

        btnReset=Button(btn_frame,text="RESET",command=self.reset,font=("arial",12,"bold"),bg="black",fg="gold",width=8,padx=1)
        btnReset.grid(row=0,column=3,padx=1)

    # ==========================LABEL FRAME====================================
        Table_Frame=LabelFrame(self.root,bd=2,relief=RIDGE,text="Show Room details",font=("times new roman",18,"bold"),padx=2)
        Table_Frame.place(x=600,y=55,width=600,height=350)

        scroll_x=ttk.Scrollbar(Table_Frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(Table_Frame,orient=VERTICAL)

        self.room_table=ttk.Treeview(Table_Frame,columns=("Floor","RoomNo","RoomType"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)

        self.room_table.heading("Floor",text="Floor")
        self.room_table.heading("RoomNo",text="Room No.")
        self.room_table.heading("RoomType",text="Room Type")

        self.room_table["show"]="headings"

        self.room_table.column("Floor",width=100)
        self.room_table.column("RoomNo",width=100)
        self.room_table.column("RoomType",width=100)

        self.room_table.pack(fill=BOTH,expand=1)
        self.room_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()
     
    # ADD DATA
    def add_data(self):
        if self.var_floor.get()=="" or self.var_RoomType.get()=="":
            messagebox.showerror("Error","All fields are Required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into details values(%s,%s,%s)",(
                                                                        self.var_floor.get(),
                                                                        self.var_RoomNo.get(),
                                                                        self.var_RoomType.get()
                                                                                    ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("SUCCESS","New Room Added Successfully",parent=self.root)
            except Exception as es:
                messagebox.showwarning("Warning",f"Some thing Went wrong:{str(es)}",parent=self.root)

    # FETCH DATA
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from details")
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
        self.var_floor.set(row[0])
        self.var_RoomNo.set(row[1])
        self.var_RoomType.set(row[2])

    # UPDATE FUNCTION
    def update(self):
        if self.var_floor.get()=="":
            messagebox.showerror("Error!","Please enter Valid Floor Number",parent=self.root)
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
            my_cursor=conn.cursor()
            my_cursor.execute("update details set Floor=%s,RoomNo=%s,RoomType=%s",(                                                                                    
                                                                                self.var_floor.get(),
                                                                                self.var_RoomNo.get(),
                                                                                self.var_RoomType.get()
                                                                                ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("UPDATE!","New Room details has been updated successfully",parent=self.root)

    # DELETE FUNCTION
    def Delete(self):
        Delete=messagebox.askyesno("Hotel Management System","Do you want to delete this Room Details",parent=self.root)
        if Delete>0:
            conn=mysql.connector.connect(host="localhost",username="root",password="admin",database="Hotel")
            my_cursor=conn.cursor()
            query="delete from details where RoomNo=%s"
            value=(self.var_RoomNo.get(),)
            my_cursor.execute(query,value)
        else:
            if not Delete:
                return
        conn.commit()
        self.fetch_data()
        conn.close()
  
    # RESET FUNCTION
    def reset(self):
        self.var_floor.set("")
        self.var_RoomNo.set("")
        self.var_RoomType.set("")



if __name__=="__main__":
    root=Tk()
    obj=DetailsRoom(root)
    root.mainloop()
