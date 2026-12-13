from tkinter import Tk,Label,Frame,Entry,Button,simpledialog,messagebox
# simpledialog return pop-up_win with ('title'&'msg')
from tkinter.ttk import Combobox    # combobox return dropdown feature
from PIL import Image,ImageTk
import time
import generator
import sqlite3
import mailing
import tables
tables.create_tables()

def update_dt():
    datetime=time.strftime('%d-%m-%Y %r')   #fetch system datetime
    dt_lbl.config(text=datetime)
    dt_lbl.after(1000,update_dt)    #It is used to update date & time every 1000ms(1 sec)
    
root_win=Tk()
root_win.state('zoomed')
root_win.configure(bg='limegreen')

title_lbl=Label(root_win,text='Banking simulator',bg='limegreen',fg='purple',
          font=('ariel',50,'bold','underline'))
title_lbl.pack()

datetime=time.strftime('%d-%m-%Y %r')
dt_lbl=Label(root_win,text=datetime,fg='blue',bg='limegreen',
             font=('ariel',20,'bold'))#
dt_lbl.pack()
update_dt()

img=Image.open('bank_logo.jpg').resize((450,125))   #resize((width,height)) 
tkimg=ImageTk.PhotoImage(img,master=root_win)     # img var val converting into tkinter format

logo_lbl=Label(root_win,image=tkimg)
logo_lbl.place(relx=.011,rely=0)

img2=Image.open('bank_logo2.jpg').resize((450,129))
tkimg2=ImageTk.PhotoImage(img2,master=root_win)

logo2_lbl=Label(root_win,image=tkimg2)
logo2_lbl.place(relx=.694,rely=0)

footer_lbl=Label(root_win,text='Shivender Kumar\tshivender9999@gmail.com\n mob:9990150513',bg='limegreen',
                 fg='brown',font=('ariel',15,'bold'))
footer_lbl.pack(side='bottom',pady=11)

# ---------------------------Main Screen----------------------------------------
def main_screen():
    frm=Frame(root_win)        # this frm destroy when destroy() call anywhere in this 
    frm.configure(bg='powderblue',highlightbackground='black',highlightthickness=1)
    frm.place(relx=.01,rely=.16,relwidth=.98,relheight=.74,)
    # this frm destroy when destroy() call anywhere in this function.
    
    user_lbl=Label(frm,text='User',font=('ariel',20,'bold'),bg='powderblue',fg='red')
    user_lbl.place(relx=.3, rely=.07)
    
    user_combo=Combobox(frm,values=['---SELECT---','Admin','Customer'],font=('ariel',15))
    user_combo.place(relx=.42, rely=.07)
    user_combo.current([0])              # return 0_index --select-- val in combobox
    
    acn_lbl =Label(frm,text='ACN',font=('ariel',20,'bold'),bg='powderblue',fg='red')
    acn_lbl.place(relx=.3, rely=.25)
    
    acn_entry=Entry(frm,text='ACN',font=('ariel',20,'bold'),bd=5)
    acn_entry.place(relx=.4, rely=.25)
    acn_entry.focus()
    
    pass_lbl=Label(frm,text='PASS',font=('ariel',20,'bold'),bg='powderblue',fg='red')
    pass_lbl.place(relx=.3, rely=.35)
    
    pass_entry=Entry(frm,text='PASS',font=('ariel',20,'bold'),bd=5,show='*')
    pass_entry.place(relx=.4, rely=.35)
    
    global gen_cap   # making gen_cap var as global var so that we use anywhere gen_cap var
    gen_cap=generator.captcha()
    cap_lbl=Label(frm,text=gen_cap,font=('Typo Grotesk',20,'bold'),bg='white',
                  fg='purple',width=9)#
    cap_lbl.place(relx=.45, rely=.45)
    
    def refresh():
        global gen_cap  # making gen_cap var as global var so that we use anywhere gen_cap var
        gen_cap=generator.captcha()
        cap_lbl.config(text=gen_cap)
    
    refresh_btn=Button(frm,text='⭮',font=('Dirty Ego',15,'bold'),bg='pink',
                       fg='purple',width=4,command=refresh,bd=3)#
    refresh_btn.place(relx=.57,rely=.45)

    captcha_lbl=Label(frm,text='Captcha',font=('ariel',18,'bold'),
                      bg='powderblue',fg='purple')
    captcha_lbl.place(relx=.3, rely=.55)
    
    cap_entry=Entry(frm,text='Enter',font=('ariel',20,'bold'),bd=5)
    cap_entry.place(relx=.4, rely=.55)
    
    def login():
        user_type=user_combo.get()      # getting user_combo var drop-down val
        user_acn=acn_entry.get()        # get func return in str value
        user_pass=pass_entry.get()      # get func return in str value
        by_user_cap=cap_entry.get()     # getting cap_entry var val
        # ----------Validation------
        if len(user_acn)==0:            # if length of user_acn var entry=0 so,empty str will come ,empty_str_len=0
            messagebox.showerror('Login','Please enter acn no.')
            return
        
        if len(user_pass)==0:           #if user_pass var entry=0 ,that mean empty str come
            messagebox.showerror('Login','Please enter password')
            return
        
        if len(by_user_cap)==0:         #if user_pass var entry=0 ,that mean empty str come
            messagebox.showerror('Login','Please enter captcha')
            return
        
        global gen_cap                  # making gen_cap var as global var so that we use anywhere gen_cap var
        gen_cap=gen_cap.replace(' ','')     # replace gen_cap var val empty str to blank str
        if by_user_cap!=gen_cap:            # if by_user_cap not equal gen_cap
            messagebox.showerror('Login','Invalid Captcha')
            return                  # only return keyword in func they will break the func 
        if user_type=='Admin':
            if user_acn=='0' and user_pass=='admin':
                frm.destroy()     # destroy main_screen frm
                admin_screen()    # admin_screen()_obj is called they return admin_screen
            else:
                messagebox.showerror('Login','Invalid Credentials')
        elif user_type=='Customer':
            conobj=sqlite3.connect(database='bank.sqlite')  #connection
            curobj=conobj.cursor()                          # make cursor_obj on conobj
            query='select * from accounts where acn=? and pass=?'    # from acn,pass_col getting acn,pass where acn=user_acn ,user_pass var value r taken
            curobj.execute(query,(user_acn,user_pass))
            tup=curobj.fetchone()   # if given user_acn,user_pass val not exists both of them than fetchone return None 
                                    # if exists than give all values in a tuple row of those user_acn,user_pass 
            conobj.close()
            if tup!=None:
                frm.destroy()       # destroy main_screen frm
                customer_screen(user_acn)   # customer_screen()_obj is called they return customer_screen
            else:
                messagebox.showerror('Login','Invalid Credentials')
        else:
            messagebox.showerror('Login','Please select user type')
            
    login_btn=Button(frm,text='Login',font=('ariel',18,'bold'),bg='limegreen',
                     fg='white',bd=4,width=9,command=login)#
    login_btn.place(relx=.4, rely=.65)
    
    def reset():
        user_combo.current(0)   # make 0_index_val as current(--select)_val by current()_func
        acn_entry.delete(0,'end')   # delete_fun del/remove data 4m entry 1st_arg as 0_index
        pass_entry.delete(0,'end')  # 2nd arg as 'end' for last (starting_index,end_index/'end')
        cap_entry.delete(0,'end') 
        user_combo.focus()          # make focus on user_combo_drop-down 
          
    reset_btn=Button(frm,text='Reset',font=('ariel',18,'bold'),bg='green',
                     fg='white',bd=4,width=9,command=reset)
    reset_btn.place(relx=.51, rely=.65)
    
    def forgot():
        frm.destroy()     # destroy main_screen frm
        forgot_screen()   # return forgot_screen after calling forgot_obj
    
    forget_btn=Button(frm,text='Forgot Password',font=('ariel',20,'bold'),
                      bg='red',fg='white',bd=3,width=18,command=forgot)#
    forget_btn.place(relx=.4, rely=.75)
    
    
main_screen()


# --------------------------------Forgot Screen----------------------------------
def forgot_screen():
    frm=Frame(root_win)
    frm.configure(bg='powderblue',highlightbackground='black',highlightthickness=1)
    frm.place(relx=.01,rely=.16,relwidth=.98,relheight=.74,)
    
    def back():
        frm.destroy()   # destroy forgot_screen frm
        main_screen()   # return main_screen after calling back_obj
    
    back_btn=Button(frm,text='Back',font=('ariel',18,'bold'),bg='gray',
                    fg='white',bd=3,width=9,command=back)#
    back_btn.place(relx=.0, rely=.0)
    
    acn_lbl =Label(frm,text='ACN',font=('ariel',20,'bold'),bg='powder blue')
    acn_lbl.place(relx=.3, rely=.25)
    
    acn_entry=Entry(frm,text='ACN',font=('ariel',20,'bold'),bd=5)
    acn_entry.place(relx=.4, rely=.25)
    acn_entry.focus()
    
    email_lbl=Label(frm,text='Email',font=('ariel',20,'bold'),bg='powder blue')
    email_lbl.place(relx=.3, rely=.35)
    
    email_entry=Entry(frm,text='Email',font=('ariel',20,'bold'),bd=5)
    email_entry.place(relx=.4, rely=.35)
    
    
    def send_forgot_otp():
        forgot_acn=acn_entry.get()      #getting val from acn_entry in forgot_acn var
        forgot_email=email_entry.get()  #getting val from email_entry in forgot_email var
        
        conobj=sqlite3.connect(database='bank.sqlite')  
        curobj=conobj.cursor()  
      # getting name,pass when acn_col=forgot_acn and email_col=forgot_email , val taken in var                      
        query='select name,pass from accounts where acn=? and email=?'      
        curobj.execute(query,(forgot_acn,forgot_email))
        tup=curobj.fetchone()   # if given forgot_acn/email val not exists than fetchone return None 
                                # if exists than give 0index_val=name ,index1_val=pass in tup a row bcuz acn is primary key  
        conobj.close()
        
        if tup!=None:       # thats means details(acn & email) exists
            sent_otp=generator.forgot_otp()
            text=f'''Hello {tup[0]} 
OTP to recover password is = {sent_otp}
            '''
            # 0_index of tup have name
            mailing.forgototp_mail(forgot_email,text)        # to argmnt =forgot_email
            messagebox.showinfo('Forgot','OTP Send to registered email')
            attempts=1
            while attempts<=3:
                attempts+=1
                by_user_otp=simpledialog.askinteger('Forgot','Enter OTP')
                if sent_otp==by_user_otp:
                    messagebox.showinfo('Password',tup[1])  # index_1 of tup have pass
                    break
                else:
                    messagebox.showwarning('Forgot','Invalid OTP, Try Again')
        else:
            by_user_acn=acn_entry.get()         # get acn_entry val in by_user_acn var
            by_user_email=email_entry.get()     # get email_entry val in by_user_email var
        
            if len(by_user_acn)==0:            #if by_user_acn var entry=0 ,that mean empty str come in entry
                messagebox.showerror('Forgot','Please enter acn no.')
                return
            
            if len(by_user_email)==0:           #if by_user_email var entry=0 ,that mean empty str come in entry
                messagebox.showerror('Forgot','Please enter email')
                return
        messagebox.showerror('Forgot','Invalid Details')
        
    otp_btn=Button(frm,text='Send OTP',font=('ariel',18,'bold'),
                   bg='limegreen',fg='white',bd=3,width=9,command=send_forgot_otp)#
    otp_btn.place(relx=.45, rely=.45)
    
    def reset():
        acn_entry.delete(0,'end') 
        email_entry.delete(0,'end')         
        acn_entry.focus()
            
    reset_btn=Button(frm,text='Reset',font=('ariel',18,'bold'),bg='green',
                        fg='white',bd=4,width=9,command=reset)#
    reset_btn.place(relx=.62, rely=.65)
    
    
    
# --------------------------------Admin Screen-------------------------------------
def admin_screen():
    frm=Frame(root_win)
    frm.configure(bg='powderblue',highlightbackground='black',highlightthickness=1)
    frm.place(relx=.01,rely=.16,relwidth=.98,relheight=.74,)
    
    wlc_lbl=Label(frm,text='Welcome Admin',font=('ariel',16,'bold'),
                  bg='powderblue',fg='orange')
    wlc_lbl.pack(pady=15)
    
    def logout():
        frm.destroy()   # destroy admin_screen frm
        main_screen()   # return main_screen after calling logout_obj
    
    logout_btn=Button(frm,text='Logout',font=('Dirty Ego',17,'bold'),bg='PapayaWhip',
                      fg='coral',width=8,bd=3,command=logout)
    logout_btn.place(relx=.915,rely=.005)
    
    # ------------------------------new--------------------------------
    def newacn_screen():          
        nfrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        nfrm.configure(bg='LimeGreen')
        nfrm.place(relx=.18,rely=.11,relwidth=.75,relheight=.8,)
        # return new_ifrm in admin_scrn after calling newacn_screen_obj
        
        title_lbl=Label(nfrm,text='This is NEW Account screen',
                        font=('ariel',16,'bold'),bg='LimeGreen',fg='white')
        title_lbl.place(relx=.35,rely=.03)
        
        name_lbl =Label(nfrm,text='Name',font=('ariel',18,'bold'),
                        bg='LimeGreen',fg='white')
        name_lbl.place(relx=.1,rely=.25)
        
        name_entry=Entry(nfrm,text='Name',font=('ariel',18,'bold'),bd=5)
        name_entry.place(relx=.18, rely=.25)
        name_entry.focus()
        
        email_lbl =Label(nfrm,text='Email',font=('ariel',18,'bold'),
                         bg='LimeGreen',fg='white')
        email_lbl.place(relx=.5,rely=.25)
        
        email_entry=Entry(nfrm,text='Email',font=('ariel',18,'bold'),bd=5)
        email_entry.place(relx=.58, rely=.25)
        
        mob_lbl =Label(nfrm,text='Mob',font=('ariel',18,'bold'),
                       bg='LimeGreen',fg='white')
        mob_lbl.place(relx=.11,rely=.45)
        
        mob_entry=Entry(nfrm,text='Mob',font=('ariel',18,'bold'),bd=5)
        mob_entry.place(relx=.18, rely=.45)
        
        adhar_lbl =Label(nfrm,text='Adhar',font=('ariel',18,'bold'),
                         bg='LimeGreen',fg='white')
        adhar_lbl.place(relx=.5,rely=.45)
        
        adhar_entry=Entry(nfrm,text='Adhar',font=('ariel',18,'bold'),bd=5)
        adhar_entry.place(relx=.58, rely=.45)
        
        def open_acn():
            name=name_entry.get()   # getting value from name_entry
            email=email_entry.get() # getting value from email_entry
            mob=mob_entry.get()     # getting value from mob_entry
            adhar=adhar_entry.get() # getting value from adhar_entry
            bal=0                   # assign balance = 0
            opendate=time.strftime('%d-%m-%Y %r')  # fetch datetime from system
            pwd=generator.password()    # calling password_func from generator_directory_module
                                            # & asign in pwd var for using as password
                
            if len(name)!=0 and len(email)!=0 and len(mob)!=0 and len(adhar)!=0:
                
                conobj=sqlite3.connect(database='bank.sqlite')  # make connection with sqlite 
                curobj=conobj.cursor()                          # call cursor_obj on conobj
                query='insert into accounts values(null,?,?,?,?,?,?,?)'     # DML command
                curobj.execute(query,(name,pwd,bal,mob,adhar,email,opendate))
                conobj.commit()                                             # commit DML command
                conobj.close()                                              # close conobj
                
                conobj=sqlite3.connect(database='bank.sqlite')  #connection
                curobj=conobj.cursor()                          # make cursor_obj on conobj
                query='select max(acn) from accounts'      #getting maximum acn_no. which come on cursor_obj , max(col_name)
                curobj.execute(query)
                acn_no=curobj.fetchone()[0]     # getting max-acn_no. by fetching 0_index value which come on cursorobj as row from fetchone
                conobj.close()
                
                text=f'''Welcome {name}
We have successfully opened your account in ABC Bank
This is your Credentials
ACN={acn_no}
Pass={pwd}
'''
                mailing.openacn_mail(email,text)
                
                messagebox.showinfo('Account Open',' We have opened your account & mailed credentials')
            else:
                if len(name)==0:            #if name var entry=0 ,that mean empty str come in name_entry
                    messagebox.showerror('New ACN','Please enter acn no.')
                    return
                        
                if len(email)==0:           #if email var entry=0 ,that mean empty str come in email_entry
                    messagebox.showerror('New ACN','Please enter email')
                    return
                        
                if len(mob)==0:            #if mob var entry=0 ,that mean empty str come in mob_entry
                    messagebox.showerror('New ACN','Please enter mob no.')
                    return
                    
                if len(adhar)==0:           #if adhar var entry=0 ,that mean empty str come in adhar_entry
                    messagebox.showerror('New ACN','Please enter adhar')
                    return
                
        open_btn=Button(nfrm,text='Open Account',font=('arial',18,'bold'),
                        bg='red',fg='white',bd=5,width=20,command=open_acn)#
        open_btn.place(relx=.3, rely=.65)
        
        def reset():
            name_entry.delete(0,'end') 
            email_entry.delete(0,'end')         
            mob_entry.delete(0,'end')
            adhar_entry.delete(0,'end')
            name_entry.focus()
            
        reset_btn=Button(nfrm,text='Reset',font=('ariel',18,'bold'),bg='green',
                        fg='white',bd=4,width=9,command=reset)
        reset_btn.place(relx=.62, rely=.65)
        
        
    newacn_btn=Button(frm,text='NEW ACN',font=('ariel',18,'bold'),bg='green',
                     fg='white',bd=3,width=10,command=newacn_screen)#
    newacn_btn.place(relx=.02, rely=.15)
    
    
    # ------------------------------view--------------------------------
    
    def viewacn_screen():
        vfrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        vfrm.configure(bg='skyblue')
        vfrm.place(relx=.18,rely=.11,relwidth=.75,relheight=.8,)
        
        title_lbl=Label(vfrm,text='This is VIEW Account screen',
                          font=('ariel',16,'bold'),bg='skyblue',fg='white')
        title_lbl.place(relx=.35,rely=.03)
        # return new_ifrm in admin_scrn after calling viewacn_screen_obj
        
        view_acn=simpledialog.askinteger('View Account','Enter ACN')  #('Title','msg')
        
        conobj=sqlite3.connect(database='bank.sqlite')  #connection
        curobj=conobj.cursor()                          # make cursor_obj on conobj
        query='select * from accounts where acn=?'      # from acn_col getting acn-no. where acn=view_acn var value r taken
        curobj.execute(query,(view_acn,))
        tup=curobj.fetchone()    # if given view_acn val not exists than fetchone return None 
                                 # if exists than give all values in tuple of those acn
        conobj.close()            
        if tup!=None:           
            messagebox.showinfo('Details',tup)
        else:
            messagebox.showerror('Details','Account does not exist')
            

    viewacn_btn=Button(frm,text='VIEW ACN',font=('ariel',18,'bold'),
                       bg='powder blue',fg='white',bd=3,width=10,
                       command=viewacn_screen)#
    viewacn_btn.place(relx=.02, rely=.45)
    
    # ------------------------------close--------------------------------
    def closeacn_screen():
        cfrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        cfrm.configure(bg='coral')
        cfrm.place(relx=.18,rely=.11,relwidth=.75,relheight=.8,)
        
        title_lbl=Label(cfrm,text='This is CLOSE Account screen',
                           font=('ariel',16,'bold'),bg='coral',fg='white')
        title_lbl.place(relx=.35,rely=.03)
        # return new_ifrm in admin_scrn after calling closeacn_screen_obj
        
        close_acn=simpledialog.askinteger('Close Account','Enter ACN') 

        conobj=sqlite3.connect(database='bank.sqlite')  #connection
        curobj=conobj.cursor()                          # make cursor_obj on conobj
        query='select name,email from accounts where acn=?'   # from name,email_cols getting name,email where acn=close_acn var value r taken
        curobj.execute(query,(close_acn,))
        tup=curobj.fetchone()    # if given close_acn val not exists than fetchone return None 
                                 # if exists than give all values in tuple of those acn
        conobj.close()            
        if tup!=None:           
            otp=generator.close_otp()     # calling close_otp_func from generator dir_module
            text=f'Hello {tup[0]}\nOTP to close your Account:{otp}' # 0_index of tuple have name & send otp via text_var
            mailing.closeotp_mail(tup[1],text)      # index_1 of tuple have email & text-var on gamil.Message_func
            messagebox.showinfo('Close','we have sent otp to close account')
            entr_otp=simpledialog.askinteger('Close ACN','Enter OTP')
            if otp==entr_otp:
                conobj=sqlite3.connect(database='bank.sqlite')  
                curobj=conobj.cursor()                          
                query='delete from accounts where acn=?'   # delete acn if acn=close_acn var val teken r have.
                curobj.execute(query,(close_acn,))
                conobj.commit()
                conobj.close()
                messagebox.showinfo('Close','Account closed')
            else:
                messagebox.showerror('Close Account','Invalid OTP')
        else:
            messagebox.showerror('Close','Account does not exist')
            
    closeacn_btn=Button(frm,text='CLOSE ACN',font=('ariel',18,'bold'),bg='red',
                     fg='white',bd=3,width=10,command=closeacn_screen)#
    closeacn_btn.place(relx=.02, rely=.75)


# ----------------------------Customer Screen--------------------------------------
def customer_screen(user_acn):
    frm=Frame(root_win)
    frm.configure(bg='powderblue',highlightbackground='black',highlightthickness=1)
    frm.place(relx=.01,rely=.16,relwidth=.98,relheight=.74,)
    
    conobj=sqlite3.connect(database='bank.sqlite')  #connection
    curobj=conobj.cursor()                          # make cursor_obj on conobj
    query='select name from accounts where acn=?'   #getting name from name_col acn=user_acn var val r taken 
    curobj.execute(query,(user_acn,))
    name=curobj.fetchone()[0]     # getting name by fetching 0_index value which come on cursorobj as row from fetchone
    conobj.close()
    
    wlc_lbl=Label(frm,text=f'Welcome {name.capitalize()}',font=('ariel',16,'bold'),
                  bg='powderblue',fg='orange')
    wlc_lbl.pack(pady=15)
    
    def logout():
        frm.destroy()   # destroy customer_screen frm
        main_screen()   # return main_screen after calling logout_obj
    
    logout_btn=Button(frm,text='Logout',font=('Dirty Ego',17,'bold'),bg='PapayaWhip',
                      fg='coral',width=8,bd=3,command=logout)
    logout_btn.place(relx=.915,rely=.005)
    
    # ------------show-screen-------
    def show():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        ifrm.configure(bg='LimeGreen')
        ifrm.place(relx=.18,rely=.11,relwidth=.75,relheight=.8,)
        
        show_title_lbl=Label(ifrm,text='This is Show Details screen',
                         font=('ariel',16,'bold'),bg='LimeGreen',fg='white')
        show_title_lbl.place(relx=.35,rely=.03)
        
        conobj=sqlite3.connect(database='bank.sqlite') 
        curobj=conobj.cursor()                          
        query='select * from accounts where acn=?'   # get all_col val acn=user_acn a row in tup
        curobj.execute(query,(user_acn,))
        tup=curobj.fetchone()                     # fetching tup indexs 1 by 1 below & labed
        conobj.close()
        
        text = f'''      
Account No      = {tup[0]:>35}

Acc Open Date   = {tup[7]:>35}

Acc Adhar No    = {tup[5]:>35}

Acc Mob         = {tup[4]:>35}

Acc Bal         = {tup[3]:>35}
'''
        info_lbl=Label(ifrm,text=text,font=('arial',20),bg='LimeGreen',fg='blue')
        info_lbl.place(relx=.2,rely=.1)#
        
    # ------------edit-screen-------
    def edit():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        ifrm.configure(bg='LimeGreen')
        ifrm.place(relx=.18,rely=.11,relwidth=.75,relheight=.8,)
        
        edit_title_lbl=Label(ifrm,text='This is Customer Details screen',
                         font=('ariel',16,'bold'),bg='LimeGreen',fg='white')
        edit_title_lbl.place(relx=.35,rely=.03)
        
        name_lbl =Label(ifrm,text='Name',font=('ariel',18,'bold'),bg='LimeGreen',fg='white')
        name_lbl.place(relx=.1,rely=.25)
        
        name_entry=Entry(ifrm,text='Name',font=('ariel',18,'bold'),bd=5)
        name_entry.place(relx=.18, rely=.25)
        name_entry.focus()
        
        email_lbl =Label(ifrm,text='Email',font=('ariel',18,'bold'),bg='LimeGreen',fg='white')
        email_lbl.place(relx=.5,rely=.25)
        
        email_entry=Entry(ifrm,text='Email',font=('ariel',18,'bold'),bd=5)
        email_entry.place(relx=.58, rely=.25)
        
        mob_lbl =Label(ifrm,text='Mob',font=('ariel',18,'bold'),bg='LimeGreen',fg='white')
        mob_lbl.place(relx=.11,rely=.45)
        
        mob_entry=Entry(ifrm,text='Mob',font=('ariel',18,'bold'),bd=5)
        mob_entry.place(relx=.18, rely=.45)
        
        pass_lbl =Label(ifrm,text='Pass',font=('ariel',18,'bold'),bg='LimeGreen',fg='white')
        pass_lbl.place(relx=.5,rely=.45)
        
        pass_entry=Entry(ifrm,text='Pass',font=('ariel',18,'bold'),bd=5)
        pass_entry.place(relx=.58, rely=.45) 
        
        conobj=sqlite3.connect(database='bank.sqlite') 
        curobj=conobj.cursor()                          
        query='select name,email,mob,pass from accounts where acn=?'   # get given val when acn=user_acn ,a row in tup
        curobj.execute(query,(user_acn,))
        tup=curobj.fetchone()                     # fetching tup all cols row
        conobj.close()
        
        name_entry.insert(0,tup[0])     # insert name in name_entry form 0_index to tup_0_index_val 
        email_entry.insert(0,tup[1])    # insert email in email_entry form 0_index to tup_1_index_val
        mob_entry.insert(0,tup[2])      # insert mob in mob_entry form 0_index to tup_2_index_val
        pass_entry.insert(0,tup[3])     # insert pass in pass_entry form 0_index to tup_3_index_val
        
        def update_detail():
            name=name_entry.get()   # getting name_entry val in name var
            email=email_entry.get() # getting email_entry val in email var
            mob=mob_entry.get()     # getting mob_entry val in mob var
            pwd=pass_entry.get()    # getting pass_entry val in pwd var
            
            if len(name)!=0 and len(email)!=0 and len(mob)!=0 and len(pwd)!=0:
            
                conobj=sqlite3.connect(database='bank.sqlite') 
                curobj=conobj.cursor()       
                #name_col=name_var ,email_col=email_var, mob_col=mob_var, pwd_col=pwd_var ,acn=user_acn                  
                query='update accounts set name=?,email=?,mob=?,pwd=?,where acn=?'   
                curobj.execute(query,(name,email,mob,pwd,user_acn,))
                conobj.commit()                   
                conobj.close()
                messagebox.showinfo('Update','Details Updated')
                
            else: 
                if len(name)==0:            #if by_user_name var entry=0 ,that mean empty str come in name_entry
                    messagebox.showerror('Edit ACN','Please enter acn no.')
                    return
                
                if len(email)==0:           #if by_user_email var entry=0 ,that mean empty str come in email_entry
                    messagebox.showerror('Edit ACN','Please enter email')
                    return
            
                if len(mob)==0:            #if by_user_mob var entry=0 ,that mean empty str come in mob_entry
                    messagebox.showerror('Edit ACN','Please enter mob no.')
                    return
                
                if len(pwd)==0:            #if by_user_pass var entry=0 ,that mean empty str come in pass_entry
                    messagebox.showerror('Edit ACN','Please enter mob no.')
                    return
            
        update_btn=Button(ifrm,text='Update & Save',font=('ariel',18,'bold'),bg='red',
                     fg='white',bd=5,width=20,command=update_detail)#
        update_btn.place(relx=.3, rely=.65)
        
        def reset():
            name_entry.delete(0,'end') 
            email_entry.delete(0,'end')         
            mob_entry.delete(0,'end')
            pass_entry.delete(0,'end')
            name_entry.focus()
            
        reset_btn=Button(ifrm,text='Reset',font=('ariel',18,'bold'),bg='green',
                        fg='white',bd=4,width=9,command=reset)
        reset_btn.place(relx=.62, rely=.65)
        
    # ------------deposit-screen-------
    def deposit():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        ifrm.configure(bg='LimeGreen')
        ifrm.place(relx=.18,rely=.11,relwidth=.75,relheight=.8,)
        
        deposit_title_lbl=Label(ifrm,text='This is Deposit Detials screen',
                         font=('ariel',16,'bold'),bg='LimeGreen',fg='white')
        deposit_title_lbl.place(relx=.35,rely=.03)
        
        deposit_amt=simpledialog.askinteger('Deposit','Amount')
        if deposit_amt==None:   # agr deposite_amt none agya simpledilog_widget cancel krne pe to  
            return              # return keyword laga ke func obhi break kr denge func age chalega nahi
        
        conobj=sqlite3.connect(database='bank.sqlite')  
        curobj=conobj.cursor()     
      # query='update accounts set bal=bal+deposit_amt where acn=user_acn'                     
        query='update accounts set bal=bal+? where acn=?'   #update bal_col where acn=user_acn var val r taken 
        curobj.execute(query,(deposit_amt,user_acn))
        conobj.commit()
        conobj.close()
        messagebox.showinfo('Deposit',f'{deposit_amt} deposited')
        
    # ------------withdraw-screen-------    
    def withdraw():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        ifrm.configure(bg='LimeGreen')
        ifrm.place(relx=.18,rely=.11,relwidth=.75,relheight=.8,)
        
        withdraw_title_lbl=Label(ifrm,text='This is Withdraw Details screen',
                            font=('ariel',16,'bold'),bg='LimeGreen',fg='white')
        withdraw_title_lbl.place(relx=.35,rely=.03)
        
        withdraw_amt=simpledialog.askinteger('Withdraw','Amount')
        if withdraw_amt==None:   # agr withdraw_amt none agya simpledilog_widget cancel krne pe to  
            return               # return keyword laga ke func obhi break kr denge func age chalega nahi
        
        conobj=sqlite3.connect(database='bank.sqlite') 
        curobj=conobj.cursor()                          
        query='select bal from accounts where acn=?'   # get bal_col val acn=user_acn a row in tup
        curobj.execute(query,(user_acn,))
        bal=curobj.fetchone()[0]                # fetching a row of tup 0_index where bal have 
        conobj.close()
        
        if bal>=withdraw_amt:
            conobj=sqlite3.connect(database='bank.sqlite')  
            curobj=conobj.cursor()     
          # query='update accounts set bal=bal-withdraw_amt where acn=user_acn'                     
            query='update accounts set bal=bal-? where acn=?'   #update bal_col where acn=user_acn var val r taken 
            curobj.execute(query,(withdraw_amt,user_acn))
            conobj.commit()
            conobj.close()
            messagebox.showinfo('Withdraw',f'{withdraw_amt} withdraw')
        else:
            messagebox.showerror('Withdraw','Insufficient bal')
            
    # ------------transfer-screen-------        
    def transfer():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        ifrm.configure(bg='LimeGreen')
        ifrm.place(relx=.18,rely=.11,relwidth=.75,relheight=.8,)
        
        transfer_title_lbl=Label(ifrm,text='This is Transfer Details screen',
                            font=('ariel',16,'bold'),bg='LimeGreen',fg='white')
        transfer_title_lbl.place(relx=.35,rely=.03)
        
        transfer_toacn=simpledialog.askinteger('Transfer','To ACN')
        if transfer_toacn==None:   # agr transfer_toacn None agya simpledilog_widget cancel krne pe to  
            return              # return keyword laga ke func obhi break kr denge func age chalega nahi
        
        
        conobj=sqlite3.connect(database='bank.sqlite') 
        curobj=conobj.cursor()                          
        query='select * from accounts where acn=?'   # get all_col val acn=transfer_toacn a row in tup
        curobj.execute(query,(transfer_toacn,))
        tup=curobj.fetchone()                     # fetching tup all cols row
        conobj.close()
        if tup!=None:
            uamt=simpledialog.askfloat('Transfer','Amount')
            
            conobj=sqlite3.connect(database='bank.sqlite') 
            curobj=conobj.cursor()                          
            query='select bal from accounts where acn=?'   # get bal_col val acn=user_acn a row in tup
            curobj.execute(query,(user_acn,))
            bal=curobj.fetchone()[0]                # fetching a row of tup 0_index where bal have 
            conobj.close()
            
            if bal>=uamt:
                conobj=sqlite3.connect(database='bank.sqlite')  
                curobj=conobj.cursor()        
    # any sql 2 or more command write in transcation so that rollback possible if run 1.
            # query1='update accounts set bal=bal-uamt where acn=user_acn' 
            # query2='update accounts set bal=bal+transfer_toacn where acn=user_acn'                    
                query1='update accounts set bal=bal-? where acn=?'   #update bal_col where acn=user_acn var val r taken 
                query2='update accounts set bal=bal+? where acn=?'   #update bal_col where acn=transter_toacn var val r taken
                curobj.execute(query1,(uamt,user_acn))
                curobj.execute(query2,(uamt,transfer_toacn))
                conobj.commit()
                conobj.close()
                messagebox.showinfo('Transfer',f'{uamt} transfered to {transfer_toacn}')
            else:
                messagebox.showerror('Withdraw','Insufficient bal')
               
        else:
            messagebox.showerror('Transfer','Invalid To ACN')
        
    
    show_btn=Button(frm,text='Show details',font=('ariel',18,'bold'),bg='green',
                     fg='white',bd=3,width=12,command=show)#
    show_btn.place(relx=.02, rely=.15)
    
    edit_btn=Button(frm,text='Edit profile',font=('ariel',18,'bold'),bg='powder blue',
                     fg='white',bd=3,width=12,command=edit)#
    edit_btn.place(relx=.02, rely=.30)
    
    deposit_btn=Button(frm,text='Deposits',font=('ariel',18,'bold'),bg='red',
                     fg='white',bd=3,width=12,command=deposit)#
    deposit_btn.place(relx=.02, rely=.45)
    
    withdraw_btn=Button(frm,text='Withdraw',font=('ariel',18,'bold'),bg='powder blue',
                     fg='white',bd=3,width=12,command=withdraw)#
    withdraw_btn.place(relx=.02, rely=.60)
    
    transfer_btn=Button(frm,text='Transfer',font=('ariel',18,'bold'),bg='red',
                     fg='white',bd=3,width=12,command=transfer)#
    transfer_btn.place(relx=.02, rely=.75)
    
    

root_win.mainloop()    # make root_win visible