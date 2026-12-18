from tkinter import *
from tkinter import ttk
from sqlfunctions import *
from passwordManagerWindow import Application


root = Tk()

class Login():
    def __init__(self):

        createTable()
        self.front()
        self.frame()
        self.widgets()

        root.mainloop()



    def front(self):
        root.title("Login into Password Management")
        root.geometry("700x500")
        root.minsize(width=500, height=300)
        root.maxsize(width=1080, height=600)


    def frame(self):
        self.backgroundframe = Frame(root, border=4, bg="#042a92")
        self.backgroundframe.place(relx=0.01, rely=0.01, relwidth=0.98, relheight=1)

        self.loginframe = Frame(self.backgroundframe, border=4, bg="#ffffff")
        self.loginframe.place(relx=0.25, rely=0.25, relwidth=0.5, relheight=0.5)

        Label(self.loginframe, text="LOGIN", font=("arial",14), bg="#ffffff", fg="#000000").place(relx=0.4, rely=0.1)


    def widgets(self):
        ## Labels

        ## Username
        self.user = Label(self.loginframe, text="Username:", bg="#ffffff", fg="#000000", font=('verdana',11))
        self.user.place(relx=0.1, rely=0.26)

        self.user_entry = Entry(self.loginframe)
        self.user_entry.place(relx=0.35, rely=0.26)

        ## Password
        self.password = Label(self.loginframe, text="Password:", bg="#ffffff", fg="#000000", font=('verdana',11))
        self.password.place(relx=0.1, rely=0.4)

        self.password_entry = Entry(self.loginframe, show="*")
        self.password_entry.place(relx=0.35, rely=0.4)


        ## Buttons

        self.register_btn = Button(self.loginframe, text="Register", bd=3, command=self.handle_register)
        self.register_btn.place(relx=0.1, rely=0.8)

        self.login_btn = Button(self.loginframe, text="Login", bd=3, command=self.handle_login)
        self.login_btn.place(relx=0.4, rely=0.8)

        self.delete_btn = Button(self.loginframe, text="Delete", bd=3, bg="#ff1010", fg="#ffffff", command=self.handle_delete)
        self.delete_btn.place(relx=0.7, rely=0.8)

        # ERRORS MESSAGE

        self.errormsg = Label(self.loginframe, bg="#ffffff")
        self.errormsg.place(relx=0.3, rely=0.65)

    def handle_register(self):

        username = self.user_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            self.errormsg.config(text="All fields are required.", fg="#870000")
            return

    
        successRegister, registermsg = registerUser(username, password)

        if successRegister:
            self.errormsg.config(text=registermsg, fg="#00b321")
        else:
            self.errormsg.config(text=registermsg, fg="#ff2525")
       



    def handle_delete(self):

        username = self.user_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            self.errormsg.config(text="All fields are required.", fg="#870000")
            return

        successDelete, deletemsg = deleteUser(username, password)

        if successDelete:
            self.errormsg.config(text=deletemsg, fg="#00b321")
        else:
            self.errormsg.config(text=deletemsg, fg="#ff2525")


    def handle_login(self):

        username = self.user_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            self.errormsg.config(text="All fields are required.", fg="#870000")
            return

        try:
            successLogin, loginmsg, user_id = loginUser(username, password)

            if successLogin:
                self.errormsg.config(text=loginmsg, fg="#00b321")
                root.withdraw()
                Application(user_id)
                
            else:
                self.errormsg.config(text=loginmsg, fg="#ff2525")

        except ValueError:
            self.errormsg.config(text="User or password is incorrect!", fg="#ff2525")
