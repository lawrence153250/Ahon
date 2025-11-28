import tkinter as tk
from tkinter import messagebox

def checkout():
    checkout1 = checkoutz_entry.get()
    return1 = returnz_entry.get()
    name = name_entry.get()
    address = address_entry.get()
    id_number = idnum_entry.get()
    id_type = id_var.get()
    payment_method = payment_var.get()
    amountprice = amount_entry.get()
    
    if name and address and id_number and id_type and payment_method and amountprice and checkout1 and return1:
        new_window = tk.Tk()
        new_window.title("Confirmation")
        new_window.geometry("640x360+650+250")

        confirm_label = tk.Label(new_window, text=f"Is your information correct, {name}?")
        confirm_label.grid(row=0, column=2, padx=10, pady=10)
    
        dcheckout_label = tk.Label(new_window, text=f"Date of Checkout: {checkout1}")
        dcheckout_label.grid(row=2, column=1, padx=10, pady=10, sticky="w")
        

        rcheckout_label = tk.Label(new_window, text=f"Date of Return: {return1}")
        rcheckout_label.grid(row=2, column=3, padx=10, pady=10, sticky="w")
      

        name1_label = tk.Label(new_window, text=f"Name: {name}")
        name1_label.grid(row=3, column=1, padx=10, pady=10, sticky="w")
       

        address1_label = tk.Label(new_window, text=f"Address: {address}")
        address1_label.grid(row=3, column=3, padx=10, pady=10, sticky="w")
        

        typeID_label = tk.Label(new_window, text=f"ID Type: {id_type}")
        typeID_label.grid(row=4, column=1, padx=10, pady=10, sticky="w")    

        numID_label = tk.Label(new_window, text=f"ID Number: {id_number}")
        numID_label.grid(row=4, column=3, padx=10, pady=10, sticky="w")
       

        pmethod_label = tk.Label(new_window, text=f"Payment Method: {payment_method}")
        pmethod_label.grid(row=5, column=1, padx=10, pady=10, sticky="w")
        

        amountP_label = tk.Label(new_window, text=f"Total Amount: {amountprice}")
        amountP_label.grid(row=5, column=3, padx=10, pady=10, sticky="w")

        confirm1_button = tk.Button(new_window, text="Confirm", font=('Helvetica', 12, 'bold'), bg="#454f57", fg="white", command=new_window.destroy)
        confirm1_button.grid(row=6, column=2, padx=10)


    else:
        messagebox.showwarning("Warning", "Please enter your information")

root = tk.Tk()
root.title("AHON Checkout Page")
root.geometry("962x601+500+150")
root.config(bg="#EFF2F3")

customer_frame = tk.Frame(root, bg="#EFF2F3")
customer_frame.pack(pady=20, side=tk.BOTTOM)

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
id_var = tk.StringVar(root)
id_var.set("Choose your ID type")
id_option = tk.OptionMenu(customer_frame, id_var, "National ID", "Passport", "Driver's License", "Student ID", "Postal ID")
id_option.grid(row=3, column=1, padx=10, pady=5, sticky="w")

tk.Label(customer_frame, text="ID Number:", bg="#EFF2F3").grid(row=4, column=0, padx=10, pady=5, sticky="w")
idnum_entry = tk.Entry(customer_frame, width=25)
idnum_entry.grid(row=4, column=1, padx=10, pady=5, sticky="w")

tk.Label(customer_frame, text="Payment Method:", bg="#EFF2F3").grid(row=3, column=2, padx=10, pady=5, sticky="w")
payment_var = tk.StringVar(root)
payment_var.set("Choose your method")
payment_option = tk.OptionMenu(customer_frame, payment_var, "Cash", "Credit Card", "Debit Card")
payment_option.grid(row=3, column=3, padx=10, pady=5, sticky="w")

tk.Label(customer_frame, text="Amount:", bg="#EFF2F3").grid(row=4, column=2, padx=10, pady=5, sticky="w")
amount_entry = tk.Entry(customer_frame, width=25)
amount_entry.grid(row=4, column=3, padx=10, pady=5, sticky="w")

checkout_button = tk.Button(customer_frame, text="Checkout", font=('Helvetica', 12, 'bold'), bg="#454f57", fg="white", command=checkout)
checkout_button.grid(row=8, columnspan=5, pady=10)

root.mainloop()