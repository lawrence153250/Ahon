import tkinter as tk
from tkinter import ttk

# Create the main window
root = tk.Tk()
root.title("Listing Page")
root.geometry("962x601+500+150")
root.configure(bg="#eff2f3")

def set_resized_image(label, image_path, width, height):
    img = tk.PhotoImage(file=image_path)
    img_resized = img.subsample(int(img.width() / width), int(img.height() / height))
    label.config(image=img_resized)
    label.image = img_resized

# Create Header grouped box
header_frame = tk.Frame(root)
header_frame.grid(row=0, column=0)

# Picture Placeholder
image_path = "logo.png"  # Replace with the actual path to your image
placeholder_label = tk.Label(root, bg="#eff2f3")
placeholder_label.place(x=430, y=10)

# Set resized image for the placeholder
set_resized_image(placeholder_label, image_path, width=100, height=50)



# Editing Buttons
edit_frame = tk.Frame(root)
edit_frame.place(x=30, y=125)

dashboard = tk.Label(edit_frame, text="Dashboard", font=("Helvetica", 14, "bold"),justify="left")
dashboard.grid(row = 0, column=0, pady=(0, 3))

list_bike_but = tk.Button(edit_frame, text="List a Bike", width=15)
list_bike_but.grid(row=1, column=0, pady=(0, 3))

delete_bike_but = tk.Button(edit_frame, text="Delete Listing", width=15)  
delete_bike_but.grid(row=2, column=0, pady=(0, 3))

show_bike_but = tk.Button(edit_frame, text="Show Listing", width=15)
show_bike_but.grid(row=3, column=0, pady=(0, 3))

edit_list_but = tk.Button(edit_frame, text="Edit listing", width=15)
edit_list_but.grid(row=4, column=0, pady=(0, 3))


# Create product data
product_data = [
    {"name": "GIANT TALON 29 2 2022", "description": "PACE ON CLIMBS", "price": "₱260/day", "image_path": "GT.png"},
    {"name": "GIANT CONTEND AR", "description": "ALL-ROUNDER", "price": "₱830/day", "image_path": "GC.png"},
    {"name": "GIANT REVOLT 2", "description": "ALL-ROUNDER", "price": "₱540/day", "image_path": "GR.png"},
    {"name": "GIANT XTC JR 20 LITE", "description": "LIGHTWEIGHT", "price": "₱120/day", "image_path": "GX.png"},
    {"name": "Allez Sprint Comp", "description": "SPRINT COMP", "price": "₱1334/day", "image_path": "AS.png"},
    {"name": "Tarmac SL6 Sport", "description": "HYRAULIC DISK BRAKE", "price": "₱1695/day", "image_path": "TS.png"},  
    
    
     
    
    # Add more products as needed
]

# Create the product search results frame
search_results_frame = tk.Frame(root, bg="#eff2f3")
search_results_frame.grid(row=1, column=1, pady=(30, 0), padx=(0, 100))

def create_product_frame(parent_frame, row, column, product):
    product_frame = tk.Frame(parent_frame, padx=10, pady=10, bg="#ffffff")
    product_frame.grid(row=row, column=column, padx=10, pady=10)

    # Product Image Placeholder
    product_image_label = tk.Label(product_frame, text="Product Image", bg="#ffffff")
    product_image_label.grid(row=0, column=0)

    # Product Name
    product_name_label = tk.Label(product_frame, text=product["name"], font=("Helvetica", 9, "bold"), bg="#ffffff")
    product_name_label.grid(row=1, column=0, pady=(5, 0))

    # Product Description
    product_description_label = tk.Label(product_frame, text=product["description"], bg="#ffffff")
    product_description_label.grid(row=2, column=0, pady=(5, 0))

    # Product Price
    product_price_label = tk.Label(product_frame, text=product["price"], font=("Helvetica", 9, "bold"), bg="#ffffff")
    product_price_label.grid(row=3, column=0, pady=(5, 0))

    # Rent Button
    button_rent = tk.Button(product_frame, text="Rent", width=3)
    button_rent.grid(row=3, column=1, pady=(0, 0))

    return product_frame, product_image_label

# Create product frames
product_frames = []
for i in range(2):
    for j in range(3):
        if i * 3 + j < len(product_data):
            product_frame, product_image_label = create_product_frame(search_results_frame, i, j, product_data[i * 3 + j])
            product_frames.append((product_frame, product_image_label))

# Set resized images for each product frame
for idx, (frame, image_label) in enumerate(product_frames):
    if idx < len(product_data):
        set_resized_image(image_label, product_data[idx]["image_path"], width=100, height=100)

# Adjust the row and column configuration for better alignment
for i in range(2):
    root.grid_rowconfigure(i, weight=1)
    root.grid_columnconfigure(i, weight=1)

# Start the main loop
root.mainloop()