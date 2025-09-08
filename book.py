import sqlite3
import random
import login as o
from getpass4 import getpass
conn = sqlite3.connect('parking_database_sqlite3.db')
cursor = conn.cursor()

def is_availabe(booking_place, data):
    for row in data:
        if row[0].lower() == booking_place.lower():
            if row[1] > 0:
                return True
    return False

def booking(v_number):
    print("Select the Location you want to park your vehicle")
    data = cursor.execute("SELECT * FROM parking_location").fetchall()
    for row in data:
        if o.vehicle_type in row[2].lower().split(","):
            print(row)
    while True:
        booking_place = input("Enter your booking place: ")
        if is_availabe(booking_place, data):
            cursor.execute("SELECT parking_locat FROM parking_location")
            available_locations = [row[0] for row in cursor.fetchall()]
            if booking_place in available_locations:
                cursor.execute('''UPDATE parking_location SET no_of_avail_spaces=no_of_avail_spaces-1 WHERE parking_locat=?''', (booking_place,))
                conn.commit()
                cursor.execute('''SELECT Charges, user_vehicle_type FROM charges''')
                print("Charges for vehicles are:")
                for row in cursor:
                    print(row)
                print("Proceeding to the payments...")
                payment_checking = payment()
                if payment_checking:
                    print("Parking space is booked at:", booking_place, "You can go and park there")
                    d = cursor.execute('''SELECT user_details.user_vehicle_type, charges.user_vehicle_type, user_details.username, user_details.user_vehicle_number, charges.Charges 
                  FROM user_details
                  INNER JOIN charges ON user_details.user_vehicle_type = charges.user_vehicle_type WHERE user_vehicle_number=?''',(v_number,)).fetchall()
                   
                    
                    cursor.execute('''INSERT INTO transactions (username, user_vehicle_type, user_vehicle_number,charges) VALUES (?,?,?,?)''', (d[0][2],d[0][0],d[0][3],d[0][4]))
                    conn.commit()
                    del(d)
                    break
                else:
                    print("Your payment failed, try later")
            else:
                print("Location you have entered is not found!")
                break
        else:
            print("Selected slot is not avaliable!\n Please enter another slot!!")


def payment():
    while True:
        name_of_user = input("Enter your name: ")
        card_password = getpass("Enter your account password:")
        cursor.execute("SELECT user_pin_of_card FROM user_details WHERE username=?", (name_of_user,))
        user_pin = cursor.fetchone()
        if user_pin and user_pin[0] == card_password:
            print("Your amount is debited successfully")
            return True
        else:
            print("You have entered wrong credentials! Try Again")
