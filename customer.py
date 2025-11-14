from tkinter import*
from PIL import Image,ImageTk
from tkinter import ttk

class cust_win:
    def __init__(self,root):
        self.root=root
        self.root.title("HOTEL MANAGEMENT SYSTEM")
        self.root.geometry("1295x550+230+220")

    # ========================TITLE=================================
        lbl_title=Label(self.root,text="ADD COUSTOMER DETAILS",font=("times new roman",15,"bold"),bg="black",fg="gold",bd=4,relief=RIDGE)
        lbl_title.place(x=0,y=0,width=1295,height=50)

    # ==============================LOGO=======================================
        img2=Image.open(r"C:\Users\Ram Rana\Desktop\hotel images\logohotel.png")
        img2=img2.resize((100,40),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)                        

        lbling=Label(self.root,image=self.photoimg2,bd=0,relief=RIDGE)
        lbling.place(x=5,y=2,width=140,height=40)
    
    # ==========================LABEL FRAME====================================
        labelframeleft=LabelFrame(self.root,bd=2,relief=RIDGE,text="Customer Details",font=("times new roman",18,"bold"),padx=2)
        labelframeleft.place(x=5,y=50,width=425,height=490)

    # =========================Labels and entrys=================================
    #custref
        lbl_cust_ref=Label(labelframeleft,text="Customer Ref:",font=("arial",12,"bold"),padx=2,pady=6)
        lbl_cust_ref.grid(row=0,column=0)

        entry_ref=ttk.Entry(labelframeleft,width=29,font=("arial",13,"bold"))
        entry_ref.grid(row=0,column=1)
    
    #custname
        cname=Label(labelframeleft,text="Customer Name:",font=("arial",12,"bold"),padx=2,pady=6)
        cname.grid(row=1,column=0,sticky=W)

        txtcname=ttk.Entry(labelframeleft,width=29,font=("arial",13,"bold"))
        txtcname.grid(row=1,column=1)
    
    # mother name
        lblmname=Label(labelframeleft,text="Mother Name:",font=("arial",12,"bold"),padx=2,pady=6)
        lblmname.grid(row=2,column=0,sticky=W)

        txtmname=ttk.Entry(labelframeleft,width=29,font=("arial",13,"bold"))
        txtmname.grid(row=2,column=1)

    # gender combobox
        lbl_gender=Label(labelframeleft,text="Gender:",font=("arial",12,"bold"),padx=2,pady=6)
        lbl_gender.grid(row=3,column=0,sticky=W)

        combo_gender=ttk.Combobox(labelframeleft,width=29,font=("arial",13,"bold"),state="readonly")
        combo_gender["value"]=("Male","Female","Others")
        combo_gender.current(0)
        combo_gender.grid(row=3,column=1)


    #postcode
        lblpostcode=Label(labelframeleft,text="Post Code:",font=("arial",12,"bold"),padx=2,pady=6)
        lblpostcode.grid(row=4,column=0,sticky=W)

        txtpostcode=ttk.Entry(labelframeleft,width=29,font=("arial",13,"bold"))
        txtpostcode.grid(row=4,column=1)
 
    # mobilenumber
        lblmobile=Label(labelframeleft,text="Mobile:",font=("arial",12,"bold"),padx=2,pady=6)
        lblmobile.grid(row=5,column=0,sticky=W)

        txtmobile=ttk.Entry(labelframeleft,width=29,font=("arial",13,"bold"))
        txtmobile.grid(row=5,column=1)

    # email
        lblemail=Label(labelframeleft,text="Email:",font=("arial",12,"bold"),padx=2,pady=6)
        lblemail.grid(row=6,column=0,sticky=W)

        txtemail=ttk.Entry(labelframeleft,width=29,font=("arial",13,"bold"))
        txtemail.grid(row=6,column=1)

    # nationality
        lblNationality=Label(labelframeleft,text="Nationality:",font=("arial",12,"bold"),padx=2,pady=6)
        lblNationality.grid(row=7,column=0,sticky=W)

        combo_nationality=ttk.Combobox(labelframeleft,width=29,font=("arial",13,"bold"),state="readonly")
        combo_nationality["value"]=("Indian","American","Britist")
        combo_nationality.current(0)
        combo_nationality.grid(row=7,column=1)

    # idproff type combobox
        lblIdproof=Label(labelframeleft,text="Id Proof Type:",font=("arial",12,"bold"),padx=2,pady=6)
        lblIdproof.grid(row=8,column=0,sticky=W)
        
        combo_id=ttk.Combobox(labelframeleft,width=29,font=("arial",13,"bold"),state="readonly")
        combo_id["value"]=("AdharCard","DrivingLicence","PassPort","PanCard")
        combo_id.current(0)
        combo_id.grid(row=8,column=1)

    # id number
        lblIdnumber=Label(labelframeleft,text="Id Number:",font=("arial",12,"bold"),padx=2,pady=6)
        lblIdnumber.grid(row=9,column=0,sticky=W)

        txtIdnumber=ttk.Entry(labelframeleft,width=29,font=("arial",13,"bold"))
        txtIdnumber.grid(row=9,column=1)
    
    # address
        lblAddress=Label(labelframeleft,text="Address:",font=("arial",12,"bold"),padx=2,pady=6)
        lblAddress.grid(row=10,column=0,sticky=W)

        txtaddress=ttk.Entry(labelframeleft,width=29,font=("arial",13,"bold"))
        txtaddress.grid(row=10,column=1)

    #    ==========================BUTTONS===============================================
        btn_frame=Frame(labelframeleft,bd=2,relief=RIDGE)
        btn_frame.place(x=0,y=400,width=412,height=40)

        btnAdd=Button(btn_frame,text="ADD",font=("arial",12,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnAdd.grid(row=0,column=0)
        
        btnUpdate=Button(btn_frame,text="UPDATE",font=("arial",12,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnUpdate.grid(row=0,column=1)
         
        btnDelete=Button(btn_frame,text="DELETE",font=("arial",12,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnDelete.grid(row=0,column=2)

        btnReset=Button(btn_frame,text="RESET",font=("arial",12,"bold"),bg="black",fg="gold",width=9,padx=1)
        btnReset.grid(row=0,column=3)

        
    # ==========================LABEL FRAME====================================
        Table_frame=LabelFrame(self.root,bd=2,relief=RIDGE,text="View Details And Search System",font=("times new roman",18,"bold"),padx=2)
        Table_frame.place(x=435,y=50,width=860,height=490)

        lblSearchBy=Label(Table_frame,text="Search By:",font=("arial",12,"bold"),bg="red",fg="white")
        lblSearchBy.grid(row=0,column=0,sticky=W,padx=2)

        combo_search=ttk.Combobox(Table_frame,width=24,font=("arial",13,"bold"),state="readonly")
        combo_search["value"]=("mobile","Ref")
        combo_search.current(0)
        combo_search.grid(row=0,column=1,padx=2)

        txtSearch=ttk.Entry(Table_frame,width=24,font=("arial",13,"bold"))
        txtSearch.grid(row=0,column=2,padx=2)

        btnSearch=Button(Table_frame,text="SEARCH",font=("arial",12,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnSearch.grid(row=0,column=3)

        btnShow=Button(Table_frame,text="SHOW ALL",font=("arial",12,"bold"),bg="black",fg="gold",width=10,padx=1)
        btnShow.grid(row=0,column=4)

    # ============================Show Data Table=====================================================
        detail_frame=Frame(Table_frame,bd=2,relief=RIDGE)
        detail_frame.place(x=0,y=50,width=860,height=350)

        scroll_x=ttk.Scrollbar(detail_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(detail_frame,orient=VERTICAL)

        self.cust_details_Table=ttk.Treeview(detail_frame,columns=("Ref","Name","Mother","Gender","Post","Mobile","Email","Nationality","IdProof","IdNumber","Address"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.cust_details_Table.xview)
        scroll_y.config(command=self.cust_details_Table.yview)

        self.cust_details_Table.heading("Ref",text="Refer No.")
        self.cust_details_Table.heading("Name",text="Name")
        self.cust_details_Table.heading("Mother",text="Mother Name")
        self.cust_details_Table.heading("Gender",text="Gender")
        self.cust_details_Table.heading("Post",text="PostCode")
        self.cust_details_Table.heading("Mobile",text="Mobile No.")
        self.cust_details_Table.heading("Email",text="Email Id")
        self.cust_details_Table.heading("Nationality",text="Nationality")
        self.cust_details_Table.heading("IdProof",text="Id Proof")
        self.cust_details_Table.heading("IdNumber",text="Id Number")
        self.cust_details_Table.heading("Address",text="Address")

        self.cust_details_Table["show"]="headings"
        self.cust_details_Table.column("Ref",width=100)
        self.cust_details_Table.column("Name",width=100)
        self.cust_details_Table.column("Mother",width=100)
        self.cust_details_Table.column("Gender",width=100)
        self.cust_details_Table.column("Post",width=100)
        self.cust_details_Table.column("Mobile",width=100)
        self.cust_details_Table.column("Email",width=100)
        self.cust_details_Table.column("Nationality",width=100)
        self.cust_details_Table.column("IdProof",width=100)
        self.cust_details_Table.column("IdNumber",width=100)
        self.cust_details_Table.column("Address",width=100)

        self.cust_details_Table.pack(fill=BOTH,expand=1)

    def add_data(self):


if __name__=="__main__":
    root=Tk()
    obj=cust_win(root)
    root.mainloop()