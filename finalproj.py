import tkinter as tk
from tkinter import StringVar
from tkinter import messagebox
from tkinter import ttk
import sqlite3

class ahon:
    # initialize all the things that needs to be initialized
    def __init__(self):
        self.root = tk.Tk()
        self.root.destroy()
        self.window = tk.Tk()
        self.window.destroy()
        self.display = tk.Tk()
        self.display.destroy()
        self.db = DBOperations()
        self.tree = None
        self.listings_created = False
        self.cart = []

        self.mainroot()

    #resize the logo image
    def set_resized_image(label, image_path, width, height):
        img = tk.PhotoImage(file=image_path)
        img_resized = img.subsample(int(img.width() / width), int(img.height() / height))
        label.config(image=img_resized)
        label.image = img_resized

    #the main window of the application
    def mainroot(self):
        global img
        self.root = tk.Tk()
        self.root.geometry("962x601+500+150")
        self.root.configure(bg="#EFF2F3")
        self.root.title("Home Page")
        image_path = "logo.png"
        self.img = tk.PhotoImage(file=image_path)
        self.label = tk.Label(self.root, image=self.img)
        self.label.place(x=220, y=-20)
        label1 = tk.Label(self.root, text="The Best Place to Find and Help you with your ADVENTURE", font=('Arial', 20))
        label1.place(x=110, y=50)
        label2 = tk.Label(self.root, text="Take With you Anywhere Everywhere",font=('Arial', 20))
        label2.place(x=250, y=510)
        button_login = tk.Button(self.root, text="Log in your account", command=self.login ,width=25, fg="#dcdee0", bg="#454f57")
        button_login.place(x=380, y=300)
        button_signup = tk.Button(self.root, text="Sign up for a new Account", command=self.signup ,width=25, fg="#dcdee0",bg="#454f57")
        button_signup.place(x=380, y=330)
        button_accounts = tk.Button(self.root, text="View all acounts", command=self.accounts ,width=25, fg="#dcdee0",bg="#454f57")
        button_accounts.place(x=380, y=360)
        button_listing = tk.Button(self.root, text="View Available bikes", command=self.listing ,width=25, fg="#dcdee0",bg="#454f57")
        button_listing.place(x=380, y=390)
        button_booking = tk.Button(self.root, text="Check your cart", command=self.checkout ,width=25, fg="#dcdee0",bg="#454f57")
        button_booking.place(x=380, y=420)
        button_feedback = tk.Button(self.root, text="Give us your Feedback", command=self.support ,width=25, fg="#dcdee0",bg="#454f57")
        button_feedback.place(x=380, y=450)
        
    #login page of the application
    def login(self):
        global img
        self.root.destroy()
        self.window = tk.Tk()
        self.window.geometry("962x601+500+150")
        self.window.configure(bg="#EFF2F3")
        self.window.title("Login Page")
        image_path = "logo.png"
        img = tk.PhotoImage(file=image_path)
        label = tk.Label(self.window, image=img)
        label.place(x=220, y=25)
        label_username = tk.Label(self.window, text="Username:")
        label_username.place(x=340, y=350)
        label_password = tk.Label(self.window, text="Password:")
        label_password.place(x=340, y=400)
        entry_username = tk.Entry(self.window, width=30)
        entry_username.place(x=410, y=350)
        entry_password = tk.Entry(self.window, width=30, show="*")  # Show password as asterisks
        entry_password.place(x=410, y=400)
        
        def validate_login():
            username = entry_username.get()
            password = entry_password.get()
            if username and password:  # Check if both fields are not empty
                record = self.db.search_record(username)
                if record and record[0][-1] == password:  # Check if username exists and password matches
                    messagebox.showinfo("Success", "Login successful!")
                    self.window.destroy() 
                    self.mainroot()
                else:
                    messagebox.showwarning("Error", "Invalid username or password.")
            else:
                messagebox.showwarning("Error", "Please enter both username and password.")
        
        button_login = tk.Button(self.window, text="Log In", command=validate_login, width=10, fg="#dcdee0", bg="#454f57")
        button_login.place(x=440, y=450)
        button_main = tk.Button(self.window, text="Return to Main menu", command=lambda: self.returns(self.window), width=25, fg="#dcdee0", bg="#454f57")
        button_main.place(x=750, y=550)
        self.window.mainloop()

    # sign up page of the application
    def signup(self):
        global img
        self.root.destroy()
        self.window = tk.Tk()
        self.window.geometry("962x601+500+150")
        self.window.configure(bg="#EFF2F3")
        self.window.title("Sign-Up Page")
        image_path = "logo.png"

        def add():
            passw = entry_pass.get()
            cpass = entry_cpass.get()
            if (passw==cpass):
                first_name = entry_fname.get()
                last_name = entry_lname.get()
                age = int(entry_age.get())
                email = entry_email.get()
                phone_number = entry_pnum.get()
                username = entry_user.get()
                password = entry_pass.get()
                self.db.create_record(first_name, last_name, age, email, phone_number, username, password)
                self.db.close_connection()
                messagebox.showinfo("Info", "Account created successfully")
                self.window.destroy() 
                self.mainroot()
            else:
                messagebox.showwarning("Warning", "Password must match")

        img = tk.PhotoImage(file=image_path)
        label = tk.Label(self.window, image=img)
        label.place(x=220, y=-130)
        label0 = tk.Label(self.window, text="Create Your Account", font=('Arial', 15))
        label0.place(x=380, y=200)
        label_fname = tk.Label(self.window, text="First Name:")
        label_fname.place(x=130, y=270)
        label_lname = tk.Label(self.window, text="Last Name:")
        label_lname.place(x=480, y=270)
        label_age = tk.Label(self.window, text="Age:")
        label_age.place(x=130, y=310)
        label_pnum = tk.Label(self.window, text="Phone Number:")
        label_pnum.place(x=480, y=310)
        label_user = tk.Label(self.window, text="Username:")
        label_user.place(x=130, y=350)
        label_email = tk.Label(self.window, text="Email:")
        label_email.place(x=480, y=350)
        label_pass = tk.Label(self.window, text="Password:")
        label_pass.place(x=130, y=390)
        label_cpass = tk.Label(self.window, text="Confirm Password:")
        label_cpass.place(x=480, y=390)
        button = tk.Button(self.window, text="Sign Up", command=add, width=10, fg="#dcdee0",bg="#454f57")
        button.place(x=440, y=450)
        entry_fname = tk.Entry(self.window, width=35)
        entry_fname.place(x=230, y=270)
        entry_lname = tk.Entry(self.window, width=35)
        entry_lname.place(x=610, y=270)
        entry_age = tk.Entry(self.window, width=35)
        entry_age.place(x=230, y=310)
        entry_pnum = tk.Entry(self.window, width=35)
        entry_pnum.place(x=610, y=310)
        entry_user = tk.Entry(self.window, width=35)
        entry_user.place(x=230, y=350)
        entry_email = tk.Entry(self.window, width=35)
        entry_email.place(x=610, y=350)
        entry_pass = tk.Entry(self.window, width=35)
        entry_pass.place(x=230, y=390)
        entry_cpass = tk.Entry(self.window, width=35)
        entry_cpass.place(x=610, y=390)
        button_main = tk.Button(self.window, text="Return to Main menu", command=lambda: self.returns(self.window), width=25, fg="#dcdee0",bg="#454f57")
        button_main.place(x=750, y=550)

        self.window.mainloop()

    # edit the data of the user in the database
    def edit(self, record_username):
        global img
        self.root.destroy()
        self.window = tk.Tk()
        self.window.geometry("962x601+500+150")
        self.window.configure(bg="#EFF2F3")
        self.window.title("Sign-Up Page")
        image_path = "logo.png"

        def add():
            passw = entry_pass.get()
            cpass = entry_cpass.get()
            if (passw==cpass):
                first_name = entry_fname.get()
                last_name = entry_lname.get()
                age = int(entry_age.get())
                email = entry_email.get()
                phone_number = entry_pnum.get()
                password = entry_pass.get()
                self.db.edit_record(first_name, last_name, age, email, phone_number, password, record_username)
                self.db.close_connection()
                messagebox.showinfo("Info", "Account changed successfully")
                self.window.destroy() 
                self.mainroot()
            else:
                messagebox.showwarning("Warning", "Password must match")

        img = tk.PhotoImage(file=image_path)
        label = tk.Label(self.window, image=img)
        label.place(x=220, y=-130)
        label0 = tk.Label(self.window, text="Edit Your Account", font=('Arial', 15))
        label0.place(x=380, y=200)
        label_fname = tk.Label(self.window, text="First Name:")
        label_fname.place(x=130, y=270)
        label_lname = tk.Label(self.window, text="Last Name:")
        label_lname.place(x=480, y=270)
        label_age = tk.Label(self.window, text="Age:")
        label_age.place(x=130, y=310)
        label_pnum = tk.Label(self.window, text="Phone Number:")
        label_pnum.place(x=480, y=310)
        label_email = tk.Label(self.window, text="Email:")
        label_email.place(x=480, y=350)
        label_pass = tk.Label(self.window, text="Password:")
        label_pass.place(x=130, y=350)
        label_cpass = tk.Label(self.window, text="Confirm Password:")
        label_cpass.place(x=130, y=390)
        button = tk.Button(self.window, text="Save", command=add, width=10, fg="#dcdee0",bg="#454f57")
        button.place(x=440, y=450)
        entry_fname = tk.Entry(self.window, width=35)
        entry_fname.place(x=235, y=270)
        entry_lname = tk.Entry(self.window, width=35)
        entry_lname.place(x=615, y=270)
        entry_age = tk.Entry(self.window, width=35)
        entry_age.place(x=235, y=310)
        entry_pnum = tk.Entry(self.window, width=35)
        entry_pnum.place(x=615, y=310)
        entry_email = tk.Entry(self.window, width=35)
        entry_email.place(x=615, y=350)
        entry_pass = tk.Entry(self.window, width=35)
        entry_pass.place(x=235, y=350)
        entry_cpass = tk.Entry(self.window, width=35)
        entry_cpass.place(x=235, y=390)
        button_main = tk.Button(self.window, text="Return to Main menu", command=lambda: self.returns(self.window), width=25, fg="#dcdee0",bg="#454f57")
        button_main.place(x=755, y=550)

        self.window.mainloop()

    #the feedback page of the application
    def support(self):
        self.root.destroy()
        self.window = tk.Tk()
        self.window.configure(bg="#EFF2F3")
        self.window.title("Support Page")
        self.window.geometry("962x601+500+150")
        image_path = "logo.png"  
        placeholder_label = tk.Label(self.window, bg="#eff2f3")
        placeholder_label.place(x=0, y=-20)
        ahon.set_resized_image(placeholder_label, image_path, width=150, height=150)
        def success():
            text = resizedHeight.get()
            text2 = entry2.get()
            if text and text2:
                messagebox.showinfo("Info", "Thank you, your Feedback has been sent.")
                self.window.destroy() 
                self.mainroot()
            else:
                messagebox.showwarning("Warning", "Please provide details")
        label0 = tk.Label(self.window, text= "How can we help?", font=("Arial",20))
        label0.place(x=350, y=20)
        label1 = tk.Label(self.window, text="Describe the Issue :")
        label1.place(x=180, y=100)
        resizedHeight = tk.Entry(self.window) 
        resizedHeight.place(x=180, y=125, width=600, height=80) 
        label4 = tk.Label(self.window, text="Tell us how to contact you")
        label4.place(x=180, y=220)
        label2 = tk.Label(self.window, text="Email:")
        label2.place(x=180, y=250)
        entry2 = tk.Entry(self.window, width=50)
        entry2.place(x=180, y=275)
        label3 = tk.Label(self.window, text="Additional Info (Optional)")
        label3.place(x=180, y=310)
        include_var = StringVar()
        update_var = StringVar()
        logs_var = StringVar()
        include_checkbox = tk.Checkbutton(self.window, text="Include screenshots and titles of open tabs", variable=include_var)
        include_checkbox.pack(anchor=tk.W)
        include_checkbox.place(x=180, y =330)
        updates_checkbox = tk.Checkbutton(self.window, text="Email you more info or updates",variable=update_var)
        updates_checkbox.pack(anchor=tk.W)
        updates_checkbox.place(x=180, y =350)
        logs_checkbox = tk.Checkbutton(self.window, text="Send system logs",variable=logs_var)
        logs_checkbox.pack(anchor=tk.W)
        logs_checkbox.place(x=180, y =370)
        label3 = tk.Label(self.window, text="For content changes for legal reasons, please go to Legal Help.")
        label3.place(x=300, y=440)
        button = tk.Button(self.window, fg="#dcdee0",bg="#454f57", command=success, text="Send Feedback")
        button.place(x=380, y =470, width=180)
        button_main = tk.Button(self.window, text="Return to Main menu", command=lambda: self.returns(self.window), width=25, fg="#dcdee0",bg="#454f57")
        button_main.place(x=750, y=550)
        self.window.mainloop()

    # initialize all the bike listings
    def create_listings(self):
        self.db.create_listing("GIANT TALON 29 2 2022", "PACE ON CLIMBS", "260", "GT.png")
        self.db.create_listing("GIANT CONTEND AR", "ALL-ROUNDER", "830", "GC.png")
        self.db.create_listing("GIANT REVOLT 2", "ALL-ROUNDER", "540", "GR.png")
        self.db.create_listing("GIANT XTC JR 20 LITE", "LIGHTWEIGHT", "120", "GX.png")
        self.db.create_listing("Allez Sprint Comp", "SPRINT COMP", "1334", "AS.png")
        self.db.create_listing("Tarmac SL6 Sport", "HYRAULIC DISK BRAKE", "1695", "TS.png")

    #adds another data to the listings in the database
    def add_to_list(self):
        global img
        self.root.destroy()
        self.window = tk.Tk()
        self.window.geometry("962x601+500+150")
        self.window.configure(bg="#EFF2F3")
        self.window.title("Sign-Up Page")
        image_path = "logo.png"

        def add():
                pname = entry_pname.get()
                description = entry_description.get()
                price = entry_price.get()
                imgpath = entry_imgpath.get()
                self.db.create_listing(pname, description, price, imgpath)
                self.db.close_connection()
                messagebox.showinfo("Info", "Account created successfully")

        img = tk.PhotoImage(file=image_path)
        label = tk.Label(self.window, image=img)
        label.place(x=220, y=-130)
        label0 = tk.Label(self.window, text="Enter Product Information", font=('Arial', 15))
        label0.place(x=380, y=200)
        label_pname = tk.Label(self.window, text="Product Name:")
        label_pname.place(x=130, y=270)
        label_description = tk.Label(self.window, text="Short Description:")
        label_description.place(x=480, y=270)
        label_price = tk.Label(self.window, text="Price /day:")
        label_price.place(x=130, y=350)
        label_imgpath = tk.Label(self.window, text="image path:")
        label_imgpath.place(x=480, y=350)
        button = tk.Button(self.window, text="List now", command=add, width=10, fg="#dcdee0",bg="#454f57")
        button.place(x=440, y=450)
        entry_pname = tk.Entry(self.window, width=35)
        entry_pname.place(x=230, y=270)
        entry_description = tk.Entry(self.window, width=35)
        entry_description.place(x=610, y=270)
        entry_age = tk.Entry(self.window, width=35)
        entry_price = tk.Entry(self.window, width=35)
        entry_price.place(x=230, y=350)
        entry_imgpath = tk.Entry(self.window, width=35)
        entry_imgpath.place(x=610, y=350)
        button_main = tk.Button(self.window, text="Return to Main menu", command=lambda: self.returns(self.window), width=25, fg="#dcdee0",bg="#454f57")
        button_main.place(x=750, y=550)
        self.window.mainloop()

    #edit a data listing in the database
    def edit_to_list(self, id):
        global img
        self.root.destroy()
        self.window = tk.Tk()
        self.window.geometry("962x601+500+150")
        self.window.configure(bg="#EFF2F3")
        self.window.title("Sign-Up Page")
        image_path = "logo.png"

        def add():
                pname = entry_pname.get()
                description = entry_description.get()
                price = entry_price.get()
                imgpath = entry_imgpath.get()
                self.db.edit_listing(pname, description, price, imgpath, id)
                self.db.close_connection()
                messagebox.showinfo("Info", "Account created successfully")

        img = tk.PhotoImage(file=image_path)
        label = tk.Label(self.window, image=img)
        label.place(x=220, y=-130)
        label0 = tk.Label(self.window, text="Enter Product Information", font=('Arial', 15))
        label0.place(x=380, y=200)
        label_pname = tk.Label(self.window, text="Product Name:")
        label_pname.place(x=130, y=270)
        label_description = tk.Label(self.window, text="Short Description:")
        label_description.place(x=480, y=270)
        label_price = tk.Label(self.window, text="Price /day:")
        label_price.place(x=130, y=350)
        label_imgpath = tk.Label(self.window, text="image path:")
        label_imgpath.place(x=480, y=350)
        button = tk.Button(self.window, text="List now", command=add, width=10, fg="#dcdee0",bg="#454f57")
        button.place(x=440, y=450)
        entry_pname = tk.Entry(self.window, width=35)
        entry_pname.place(x=230, y=270)
        entry_description = tk.Entry(self.window, width=35)
        entry_description.place(x=610, y=270)
        entry_age = tk.Entry(self.window, width=35)
        entry_price = tk.Entry(self.window, width=35)
        entry_price.place(x=230, y=350)
        entry_imgpath = tk.Entry(self.window, width=35)
        entry_imgpath.place(x=610, y=350)
        button_main = tk.Button(self.window, text="Return to Main menu", command=lambda: self.returns(self.window), width=25, fg="#dcdee0",bg="#454f57")
        button_main.place(x=750, y=550)
        self.window.mainloop()

    #the listing page of the application
    def listing(self):
        self.root.destroy()
        self.window = tk.Tk()
        self.window.title("Listing Page")
        self.window.geometry("962x601+500+150")
        self.window.configure(bg="#eff2f3")

        header_frame = tk.Frame(self.window)
        header_frame.grid(row=0, column=0)

        image_path = "logo.png"
        placeholder_label = tk.Label(self.window, bg="#eff2f3")
        placeholder_label.place(x=0, y=-20)
        ahon.set_resized_image(placeholder_label, image_path, width=150, height=150)

        dashboard = tk.Label(self.window, text="Dashboard", font=("Helvetica", 14, "bold"), justify="left")
        dashboard.place(x=30, y=150)
        list_bike_but = tk.Button(self.window, text="List a Bike", width=20, fg="#dcdee0", bg="#454f57", command=lambda: self.returnadd(self.window))
        list_bike_but.place(x=25, y=190)
        delete_bike_but = tk.Button(self.window, text="Delete a Listing", command=lambda: self.db.delete_listing(entry_pdnum.get()), width=20, fg="#dcdee0", bg="#454f57")
        delete_bike_but.place(x=25, y=230)
        show_bike_but = tk.Button(self.window, text="Show a Listing", width=20, fg="#dcdee0", bg="#454f57", command=lambda: self.show_a_listing(entry_pdnum.get()))
        show_bike_but.place(x=25, y=270)
        show_allbike_but = tk.Button(self.window, text="Show All Listing", width=20, fg="#dcdee0", bg="#454f57", command=self.show_all_listings)
        show_allbike_but.place(x=25, y=310)
        edit_list_but = tk.Button(self.window, text="Edit listing", width=20, fg="#dcdee0", bg="#454f57", command=lambda: self.search_list(entry_pdnum.get()))
        edit_list_but.place(x=25, y=350)
        tk.Label(self.window, text="Enter Product Number", bg="#EFF2F3").place(x=25, y=430)
        entry_pdnum = tk.Entry(self.window, width=30)
        entry_pdnum.place(x=25, y=470)

        button_main = tk.Button(self.window, text="Return to Main menu", command=lambda: self.returns(self.window), width=20, fg="#dcdee0", bg="#454f57")
        button_main.place(x=25, y=390)

        if not self.listings_created:
            self.create_listings()
            self.listings_created = True

        self.search_results_frame = tk.Frame(self.window, bg="#eff2f3")
        self.search_results_frame.grid(row=1, column=1, pady=(30, 0), padx=(0, 100))

        for i in range(2):
            self.window.grid_rowconfigure(i, weight=1)
            self.window.grid_columnconfigure(i, weight=1)

        self.window.mainloop()
    
    #Searches if the list is present in the database
    def search_list(self, id):
        records = self.db.search_listing(id)

        if records:
            self.window.destroy()
            self.mainroot()
            self.edit_to_list(id)
        else:
            messagebox.showinfo("Warning", "Listing not found.")
    
    #prints a specific listing from the database
    def show_a_listing(self, pdnum):
        product_data = self.db.show_listing(pdnum)
        self.display_product_data(product_data)

    #prints all the listing from the database
    def show_all_listings(self):
        product_data = self.db.show_all_listings()
        self.display_product_data(product_data)

    #display all the listings in a box frame
    def display_product_data(self, product_data):
        for widget in self.search_results_frame.winfo_children():
            widget.destroy()

        product_frames = []
        for i, product in enumerate(product_data):
            product_frame, product_image_label = self.create_product_frame(self.search_results_frame, i // 3, i % 3,
                                                                        product)
            product_frames.append((product_frame, product_image_label))

        for idx, (frame, image_label) in enumerate(product_frames):
            if idx < len(product_data):
                ahon.set_resized_image(image_label, product_data[idx][4], width=100, height=100)

    def create_product_frame(self, parent_frame, row, column, product):
        product_frame = tk.Frame(parent_frame, padx=10, pady=10, bg="#ffffff")
        product_frame.grid(row=row, column=column, padx=10, pady=10)
        product_image_label = tk.Label(product_frame, text="Product Image", bg="#ffffff")
        product_image_label.grid(row=0, column=0)
        product_ID = tk.Label(product_frame, text=product[0], bg="#ffffff")
        product_ID.place(x=0, y=0)
        product_name_label = tk.Label(product_frame, text=product[1], font=("Helvetica", 9, "bold"), bg="#ffffff")
        product_name_label.grid(row=1, column=0, pady=(5, 0))
        product_description_label = tk.Label(product_frame, text=product[2], bg="#ffffff")
        product_description_label.grid(row=2, column=0, pady=(5, 0))
        product_price_label = tk.Label(product_frame, text="₱ " + str(product[3]) + ' /day', font=("Helvetica", 9, "bold"), bg="#ffffff")
        product_price_label.grid(row=3, column=0, pady=(5, 0))
        button_rent = tk.Button(product_frame, text="Book Now", width=15, fg="#dcdee0", bg="#454f57", command=lambda: self.add_to_cart(product))
        button_rent.grid(row=4, column=0, pady=(0, 0))
        return product_frame, product_image_label

    #prints message if the product has been added to the cart
    def add_to_cart(self, product):
        self.cart.append(product)
        messagebox.showinfo("Success", "Product added to cart.")

    #the checkout page of the application
    def checkout(self):
        self.root.destroy()
        self.window = tk.Tk()
        self.window.title("AHON Checkout Page")
        self.window.geometry("962x601+500+150")
        self.window.config(bg="#EFF2F3")
        image_path = "logo.png"  
        placeholder_label = tk.Label(self.window, bg="#eff2f3")
        placeholder_label.place(x=0, y=-20)
        ahon.set_resized_image(placeholder_label, image_path, width=150, height=150)
        customer_frame = tk.Frame(self.window, bg="#EFF2F3")
        customer_frame.pack(pady=20, side=tk.BOTTOM)

        def check():
            checkout1 = checkoutz_entry.get()
            return1 = returnz_entry.get()
            name = name_entry.get()
            address = address_entry.get()
            id_number = idnum_entry.get()
            id_type = id_var.get()
            payment_method = payment_var.get()
            amountprice = amount_entry.get()
            if name and address and id_number and id_type and payment_method and amountprice and checkout1 and return1:
                messagebox.showinfo("Info", "You have check out successfully")
                self.cart = []
                self.returns(self.window)
            else:
                messagebox.showwarning("Warning", "Please enter all your information")

        if not self.cart:
                tk.Label(self.window, text="Your cart is empty.", font=('Helvetica', 12)).pack(pady=100)
        else:
            tk.Label(self.window, text="Cart Items:", font=('Helvetica', 12, 'bold')).pack(pady=100)
            for item in self.cart:
                tk.Label(self.window, text=f"{item[1]} - ₱{item[3]} /day").pack()

        tk.Label(customer_frame, text="Customer Information", font=('Helvetica', 14, 'bold'), bg="#EFF2F3").grid(row=0, columnspan=5, pady=10)
        tk.Label(customer_frame, text="Date of Checkout:", bg="#EFF2F3").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        checkoutz_entry = tk.Entry(customer_frame, width=25)
        checkoutz_entry.grid(row=1, column=1, padx=10, pady=5, sticky="w")
        tk.Label(customer_frame, text="Date of Return:", bg="#EFF2F3").grid(row=1, column=2, padx=10, pady=5, sticky="w")
        returnz_entry = tk.Entry(customer_frame, width=25)
        returnz_entry.grid(row=1, column=3, padx=10, pady=5, sticky="w")
        tk.Label(customer_frame, text="Name:", bg="#EFF2F3").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        name_entry = tk.Entry(customer_frame, width=25)
        name_entry.grid(row=2, column=1, padx=10, pady=5, sticky="w")
        tk.Label(customer_frame, text="Address:", bg="#EFF2F3").grid(row=2, column=2, padx=10, pady=5, sticky="w")
        address_entry = tk.Entry(customer_frame, width=25)
        address_entry.grid(row=2, column=3, padx=10, pady=5, sticky="w")
        tk.Label(customer_frame, text="Type of ID:", bg="#EFF2F3").grid(row=3, column=0, padx=10, pady=5, sticky="w")
        id_var = tk.StringVar(self.window)
        id_var.set("Choose your ID type")
        id_option = tk.OptionMenu(customer_frame, id_var, "National ID", "Passport", "Driver's License", "Student ID", "Postal ID")
        id_option.grid(row=3, column=1, padx=10, pady=5, sticky="w")
        tk.Label(customer_frame, text="ID Number:", bg="#EFF2F3").grid(row=4, column=0, padx=10, pady=5, sticky="w")
        idnum_entry = tk.Entry(customer_frame, width=25)
        idnum_entry.grid(row=4, column=1, padx=10, pady=5, sticky="w")
        tk.Label(customer_frame, text="Payment Method:", bg="#EFF2F3").grid(row=3, column=2, padx=10, pady=5, sticky="w")
        payment_var = tk.StringVar(self.window)
        payment_var.set("Choose your method")
        payment_option = tk.OptionMenu(customer_frame, payment_var, "Cash", "Credit Card", "Debit Card")
        payment_option.grid(row=3, column=3, padx=10, pady=5, sticky="w")
        tk.Label(customer_frame, text="Amount:", bg="#EFF2F3").grid(row=4, column=2, padx=10, pady=5, sticky="w")
        amount_entry = tk.Entry(customer_frame, width=25)
        amount_entry.grid(row=4, column=3, padx=10, pady=5, sticky="w")
        checkout_button = tk.Button(customer_frame, text="Checkout", font=('Helvetica', 12, 'bold'), bg="#454f57", fg="white", command=check)
        checkout_button.grid(row=8, columnspan=5, pady=10)
        button_main = tk.Button(self.window, text="Return to Main menu", command=lambda: self.returns(self.window), width=25, fg="#dcdee0",bg="#454f57")
        button_main.place(x=750, y=550)

        self.window.mainloop()

    #clear all the information from the screen in the tree
    def clear_tree(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

    #show all the record data in the database
    def showall(self):
        self.clear_tree()
        all_records = self.db.show_all_records()

        if all_records:
            print("Records found:", len(all_records))
            for record in all_records:
                self.tree.insert("", "end", values=record)
        else:
            messagebox.showinfo("Info", "No records found.")
            print("No records found.")

    #show only one specific data from the database
    def showone(self, uname):
        self.clear_tree()
        records = self.db.show_record(uname)

        if records:
            print("Records found:", len(records))
            for record in records:
                self.tree.insert("", "end", values=record)
        else:
            messagebox.showinfo("Warning", "No records found.")
            print("No records found.")
    
    #search if the data is present in the database
    def search(self, uname):
        self.clear_tree()
        records = self.db.search_record(uname)

        if records:
            self.window.destroy()
            self.mainroot()
            self.edit(uname)
        else:
            messagebox.showinfo("Warning", "Record not found.")

    #the account page of the application
    def accounts(self):
        self.root.destroy()
        self.window = tk.Tk()
        self.window.configure(bg="#EFF2F3")
        self.window.title("Accounts Page")
        self.window.geometry("962x601+500+150")

        image_path = "logo.png"
        photo = tk.Label(self.window, bg="#eff2f3")
        photo.place(x=0, y=0)
        ahon.set_resized_image(photo, image_path, width=150, height=150)

        display_frame = tk.Frame(self.window)
        display_frame.place(relx=0, rely=0, relwidth=0.33, relheight=1) 
        display_frame.pack(fill=tk.BOTH, expand=True)
        display_frame = tk.Frame(self.window)
        display_frame.place(relx=0.33, rely=0, relwidth=0.67, relheight=1) 

        self.tree = ttk.Treeview(display_frame, columns=("ID", "First Name", "Last Name", "Age", "Email", "Phone Number", "Username", "Password"))
        self.tree.heading("ID", text="ID", anchor=tk.W)
        self.tree.heading("First Name", text="First Name")
        self.tree.heading("Last Name", text="Last Name")
        self.tree.heading("Age", text="Age")
        self.tree.heading("Email", text="Email")
        self.tree.heading("Phone Number", text="Phone Number")
        self.tree.heading("Username", text="Username")
        self.tree.heading("Password", text="Password")
        self.tree.pack(fill=tk.BOTH, expand=True)

        self.tree.column("#0", width=0, stretch=tk.NO)
        self.tree.column("ID", width=1, stretch=tk.NO)
        self.tree.column("Age", width=2, stretch=tk.NO)
        self.tree.column("Username", width=4, stretch=tk.NO)
        self.tree.column("Password", width=4, stretch=tk.NO)
        for column in self.tree["columns"]:
            self.tree.column(column, width=80)
        button_show = tk.Button(self.window, text="Show an acounts", command=lambda: self.showone(entry_uname.get()), width=20, fg="#dcdee0", bg="#454f57")
        button_show.place(x=25, y=150)
        button_showall = tk.Button(self.window, text="Show all acounts", command=self.showall, width=20, fg="#dcdee0", bg="#454f57")
        button_showall.place(x=25, y=190)
        button_add = tk.Button(self.window, text="Add an account", command=lambda: self.returnsSign(self.window), width=20, fg="#dcdee0", bg="#454f57")
        button_add.place(x=25, y=230)
        button_delete = tk.Button(self.window, text="Delete an account", command=lambda: self.db.delete_record(entry_uname.get()), width=20, fg="#dcdee0", bg="#454f57")
        button_delete.place(x=25, y=270)
        button_edit = tk.Button(self.window, text="Edit an account", command=lambda: self.search(entry_uname.get()), width=20, fg="#dcdee0", bg="#454f57")
        button_edit.place(x=25, y=310)
        button_main = tk.Button(self.window, text="Return to Main menu", command=lambda: self.returns(self.window), width=20, fg="#dcdee0", bg="#454f57")
        button_main.place(x=25, y=350)
        tk.Label(self.window, text="Enter Username", bg="#EFF2F3").place(x=25, y=390)
        entry_uname = tk.Entry(self.window, width=30)
        entry_uname.place(x=25, y=430)


        self.window.mainloop()

    #closes the window and return to tha main root window
    def returnadd(self, window):
        self.window.destroy()
        self.mainroot()
        self.add_to_list()

    def returnsSign(self, window):
        self.window.destroy()
        self.mainroot()
        self.signup()

    def returns(self, window):
        self.window.destroy()
        self.mainroot()

    def run(self):
        self.root.mainloop()
        
#the database part of the application
class DBOperations:
    #initialize the database file
    def __init__(self, db_file='records.db'):
        self.conn = sqlite3.connect(db_file)
        self.c = self.conn.cursor()
        self.create_tables()
    #creates tables of records and listings
    def create_tables(self):
        self.c.execute('''CREATE TABLE IF NOT EXISTS records
                          (id INTEGER PRIMARY KEY, first_name TEXT, last_name TEXT, 
                          age INTEGER, email TEXT, phone_number TEXT, username TEXT UNIQUE, password TEXT)''')

        self.c.execute('''CREATE TABLE IF NOT EXISTS listings
                          (id INTEGER PRIMARY KEY, name TEXT, description TEXT, 
                          price REAL, image TEXT)''')

        self.conn.commit()

    #adds new record to the table
    def create_record(self, first_name, last_name, age, email, phone_number, username, password):
        db_file="records.db"
        self.conn = sqlite3.connect(db_file)
        self.c = self.conn.cursor()
        self.c.execute("INSERT INTO records (first_name, last_name, age, email, phone_number, username, password) VALUES (?, ?, ?, ?, ?, ?, ?)", 
                       (first_name, last_name, age, email, phone_number, username, password))
        self.conn.commit()
        print("Record created successfully.")

    #edits record in the table
    def edit_record(self, new_first_name, new_last_name, new_age, new_email, new_phone_number, new_password, username):
        try:
            db_file="records.db"
            self.conn = sqlite3.connect(db_file)
            self.c = self.conn.cursor()
            self.c.execute("SELECT id FROM records WHERE username=?", (username,))
            existing_record = self.c.fetchone()

            if existing_record:
                record_id = existing_record[0]
                self.c.execute("UPDATE records SET first_name=?, last_name=?, age=?, email=?, phone_number=?, password=? WHERE id=?", 
                                (new_first_name, new_last_name, new_age, new_email, new_phone_number, new_password, record_id))
                self.conn.commit()
                print("Record updated successfully.")
            else:
                print("Username not found in the database. Update operation aborted.")
        except Exception as e:
            print("Error updating record:", e)
        finally:
            self.conn.close()

    #delete a record in the table
    def delete_record(self, record_username):
        try:
            db_file="records.db"
            self.conn = sqlite3.connect(db_file)
            self.c = self.conn.cursor()
            self.c.execute("DELETE FROM records WHERE username=?", (record_username,))
            if record_username:
                self.conn.commit()
                messagebox.showinfo("Info", "Record deleted successfully.")
            else:
                messagebox.showinfo("Warning", "Record not found.")
        except sqlite3.Error as e:
            messagebox.showwarning("Warning", f"Error deleting record: {e}")
        finally:
            self.conn.close()

    #search a record in the table
    def search_record(self, record_username):
        db_file="records.db"
        self.conn = sqlite3.connect(db_file)
        self.c = self.conn.cursor()
        self.c.execute("SELECT * FROM records WHERE username=?", (record_username,))
        record = self.c.fetchall()
        if record:
            return record
        else:
            messagebox.showinfo("Warning", "Record not found.")

    #prints a single specific record
    def show_record(self, record_username):
        try:
            db_file="records.db"
            self.conn = sqlite3.connect(db_file)
            self.c = self.conn.cursor()
            self.c.execute("SELECT * FROM records WHERE username=?", (record_username,))
            record = self.c.fetchall()
            if record:
                return record
            else:
                print("Record not found.")
        except Exception as e:
            print("Error fetching records:", e)
            return []
        finally:
            self.conn.close()
    #prints all the record in the table
    def show_all_records(self):
        try:
            db_file="records.db"
            self.conn = sqlite3.connect(db_file)
            self.c = self.conn.cursor()
            self.c.execute("SELECT * FROM records")
            all_records = self.c.fetchall()
            return all_records
        except Exception as e:
            print("Error fetching records:", e)
            return []
        finally:
            self.conn.close()
    
    #create a new listing in the table
    def create_listing(self, name, description, price, image):
        db_file="records.db"
        self.conn = sqlite3.connect(db_file)
        self.c = self.conn.cursor()
        self.c.execute("SELECT id FROM listings WHERE name=?", (name,))
        existing_listing = self.c.fetchone()

        if existing_listing:
            print("Listing with the same name already exists. Cannot create duplicate listings.")
            return
        
        self.c.execute("INSERT INTO listings (name, description, price, image) VALUES (?, ?, ?, ?)", 
                       (name, description, price, image))
        self.conn.commit()
        print("Listing created successfully.")

    #search if the listing is present in the table
    def search_listing(self, listing_id):
        db_file="records.db"
        self.conn = sqlite3.connect(db_file)
        self.c = self.conn.cursor()
        self.c.execute("SELECT * FROM listings WHERE id=?", (listing_id,))
        record = self.c.fetchall()
        if record:
            return record
        else:
            messagebox.showinfo("Warning", "Record not found.")

    #edits the listing in the table
    def edit_listing(self, new_name, new_description, new_price, new_image, listing_id,):
        try:
            db_file="records.db"
            self.conn = sqlite3.connect(db_file)
            self.c = self.conn.cursor()
            self.c.execute("SELECT id FROM listings WHERE id=?", (listing_id,))
            existing_record = self.c.fetchone()

            if existing_record:
                self.c.execute("UPDATE listings SET name=?, description=?, price=?, image=? WHERE id=?", 
                       (new_name, new_description, new_price, new_image, listing_id))
                self.conn.commit()
                print("Listing updated successfully.")
            else:
                print("Username not found in the database. Update operation aborted.")
        except Exception as e:
            print("Error updating record:", e)
        finally:
            self.conn.close()

    #delete a listing in the table
    def delete_listing(self, listing_id):
        try:
            db_file="records.db"
            self.conn = sqlite3.connect(db_file)
            self.c = self.conn.cursor()
            self.c.execute("DELETE FROM listings WHERE id=?", (listing_id,))
            if listing_id:
                self.conn.commit()
                messagebox.showinfo("Info", "listing deleted successfully.")
            else:
                messagebox.showinfo("Warning", "listing not found.")
        except sqlite3.Error as e:
            messagebox.showwarning("Warning", f"Error deleting listing: {e}")
        finally:
            self.conn.close()

    #prints a specific listing in the table
    def show_listing(self, listing_id):
        db_file="records.db"
        self.conn = sqlite3.connect(db_file)
        self.c = self.conn.cursor()
        self.c.execute("SELECT * FROM listings WHERE id=?", (listing_id,))
        record = self.c.fetchall()
        if record:
            return record
        else:
            print("Record not found.")

    #prints all the listings in the table
    def show_all_listings(self):
        try:
            db_file="records.db"
            self.conn = sqlite3.connect(db_file)
            self.c = self.conn.cursor()
            self.c.execute("SELECT * FROM listings")
            all_records = self.c.fetchall()
            return all_records
        except Exception as e:
            print("Error fetching records:", e)
            return []
        finally:
            self.conn.close()
        
    #closes the connection to the database file
    def close_connection(self):
        self.conn.close()
 
#instance of the class ahon
app = ahon()
app.run()