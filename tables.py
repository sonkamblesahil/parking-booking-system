import sqlite3
import random

conn = sqlite3.connect('parking_database_sqlite3.db')
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS parking_location
            (   parking_locat TEXT,
                no_of_avail_spaces INTEGER,
                parking_vehicle_type TEXT
            )''')

cursor.execute('''CREATE TABLE IF NOT EXISTS user_details 
            (    
                 username TEXT,
                 user_vehicle_type TEXT,
                 user_vehicle_number VARCHAR,
                 user_card_number INTEGER,
                 user_pin_of_card INTEGER
                 
            )''')

cursor.execute('''CREATE TABLE IF NOT EXISTS charges 
            (    
                 user_vehicle_type TEXT,
                 Charges INTEGER
            )''')
cursor.execute('''CREATE TABLE IF NOT EXISTS transactions
               (username, 
               user_vehicle_type, 
               user_vehicle_number, 
               user_card_number, 
               charges)''')

# Sample data insertion
cursor.executemany('''INSERT INTO parking_location(parking_locat, no_of_avail_spaces, parking_vehicle_type) VALUES (?, ?, ?)''',
                   [("Airport Road Nanded", 15, "bike"),
                    ("Chetanya Nagar Nanded", 9, "car"),
                    ("Harsh Nagar Nanded", 15, "bike,car,jeep"),
                    ("Karbala Nanded", 10, "car"),
                    ("Labour Colony Nanded", 16, "car"),
                    ("Mudkhed road Nanded", 15, "car"),
                    ("Bus Stand Nanded", 35, "bike,car,jeep"),
                    ("Railway Station Nanded", 25, "bike"),
                    ("Raj Corner Nanded", 46, "bike"),
                    ("Vazirabad Nanded", 9, "car,truck"),
                    ("Vishnupuri Nanded", 12, "bike,car,jeep"),
                    ("Old Mondha Nanded", 14, "bike,truck,jeep"),
                    ("Gurudwara Nanded", 17, "car,bike"),
                    ("Taroda naka Nanded", 1, "truck")])

cursor.executemany('''INSERT INTO charges (user_vehicle_type, Charges) VALUES (?, ?)''',
                   [("bike", 20),
                    ("car", 60),
                    ("jeep",80),
                    ("truck", 100)])
conn.commit()