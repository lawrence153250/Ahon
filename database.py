import sqlite3

class DBOperations:
    def __init__(self, db_file='records.db'):
        self.conn = sqlite3.connect(db_file)
        self.c = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.c.execute('''CREATE TABLE IF NOT EXISTS records
                          (id INTEGER PRIMARY KEY, first_name TEXT, last_name TEXT, 
                          age INTEGER, email TEXT, phone_number TEXT, username TEXT, password TEXT)''')

        self.c.execute('''CREATE TABLE IF NOT EXISTS listings
                          (id INTEGER PRIMARY KEY, name TEXT, description TEXT, 
                          price REAL, image TEXT)''')

        self.conn.commit()

    def create_record(self, first_name, last_name, age, email, phone_number, username, password):
        self.c.execute("INSERT INTO records (first_name, last_name, age, email, phone_number, username, password) VALUES (?, ?, ?, ?, ?, ?, ?)", 
                       (first_name, last_name, age, email, phone_number, username, password))
        self.conn.commit()
        print("Record created successfully.")

    def edit_record(self, record_id, new_first_name, new_last_name, new_age, new_email, new_phone_number, new_username, new_password):
        self.c.execute("UPDATE records SET first_name=?, last_name=?, age=?, email=?, phone_number=?, username=?, password=? WHERE id=?", 
                       (new_first_name, new_last_name, new_age, new_email, new_phone_number, new_username, new_password, record_id))
        self.conn.commit()
        print("Record updated successfully.")

    def delete_record(self, record_id):
        self.c.execute("DELETE FROM records WHERE id=?", (record_id,))
        self.conn.commit()
        print("Record deleted successfully.")

    def show_record(self, record_id):
        self.c.execute("SELECT * FROM records WHERE id=?", (record_id,))
        record = self.c.fetchone()
        if record:
            print("Record found:")
            print("ID:", record[0])
            print("First Name:", record[1])
            print("Last Name:", record[2])
            print("Age:", record[3])
            print("Email:", record[4])
            print("Phone Number:", record[5])
            print("Username:", record[6])
            print("Password:", record[7])
        else:
            print("Record not found.")

    def show_all_records(self):
        try:
            conn = sqlite3.connect('records.db')  
            c = conn.cursor()
            c.execute("SELECT * FROM records")
            all_records = c.fetchall()
            conn.close()
            return all_records
        except Exception as e:
            print("Error fetching records:", e)
            return []
        
    def create_listing(self, name, description, price, image):
        self.c.execute("INSERT INTO listings (name, description, price, image) VALUES (?, ?, ?, ?)", 
                       (name, description, price, image))
        self.conn.commit()
        print("Listing created successfully.")

    def edit_listing(self, listing_id, new_name, new_description, new_price, new_image):
        self.c.execute("UPDATE listings SET name=?, description=?, price=?, image=? WHERE id=?", 
                       (new_name, new_description, new_price, new_image, listing_id))
        self.conn.commit()
        print("Listing updated successfully.")

    def delete_listing(self, listing_id):
        self.c.execute("DELETE FROM listings WHERE id=?", (listing_id,))
        self.conn.commit()
        print("Listing deleted successfully.")

    def show_listing(self, listing_id):
        self.c.execute("SELECT * FROM listings WHERE id=?", (listing_id,))
        listing = self.c.fetchone()
        if listing:
            print("Listing found:")
            print("ID:", listing[0])
            print("Name:", listing[1])
            print("Description:", listing[2])
            print("Price:", listing[3])
            print("Image:", listing[4])
        else:
            print("Listing not found.")

    def show_all_listings(self):
        self.c.execute("SELECT * FROM listings")
        all_listings = self.c.fetchall()
        if all_listings:
            print("All Listings:")
            for listing in all_listings:
                print("ID:", listing[0])
                print("Name:", listing[1])
                print("Description:", listing[2])
                print("Price:", listing[3])
                print("Image:", listing[4])
        else:
            print("No listings found.")

    def close_connection(self):
        self.conn.close()
 
