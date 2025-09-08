import sqlite3
import random
import book as b
import re
from getpass4 import getpass
conn = sqlite3.connect('parking_database_sqlite3.db')
cursor = conn.cursor()
pattern = r"^[A-Z]{2}[0-9]{2}[A-Z]{2}[0-9]{4}$"


def user_data():
    global vehicle_type
    while(True):
     print("1. Login\n2. Signup\n")
     log_in = input("Enter your choice: ")
     if log_in=="2" or log_in== "1" or log_in == "Signup" or log_in == "Login":
        break
     else :
        print("invalid choice please enter again!!")
    if log_in == "Signup" or log_in == "2":
        name = input("Enter your name: ")
        
       
        while True :
          vehicle_no = input("Enter your vehicle number: ")
          try :
            if re.match(pattern, vehicle_no):
                 print(f"{vehicle_no} is a valid vehicle number")
                 break
            else:
                 print(f"{vehicle_no} is not a valid vehicle number")
             
          except :
           if len(vehicle_no)>10 :
            print("invalid vehicle number...")
           else : 
            break
        cursor.execute('''SELECT user_vehicle_number FROM user_details WHERE user_vehicle_number=?''',(vehicle_no,))
        existUser = cursor.fetchone()
        
        if existUser and existUser[0]:
            print("User already exists! please Login..")
            user_data()
        else:
            while(True):
                print("Select your vehicle type:\n1. Car\n2. Bike\n3. Jeep\n4. Truck")
                vehicle_type = input("Enter your vehicle type: ").lower()
                if vehicle_type == "1":
                    vehicle_type = "car"
                    break
                elif vehicle_type == "2":
                    vehicle_type = "bike"
                    break
                elif vehicle_type == "3":
                    vehicle_type = "jeep"
                    break
                elif vehicle_type=="4":
                    vehicle_type="truck"
                    break
                else : 
                    print("invalid vehicle choice!!\nplease enter again")
            print("Generating unique id...")
            card_number = random.randint(1000000, 10000000)
            print("Welcome onboard", name, "\nYour parking card number is:", card_number)
            pin_of_card = getpass("Set your Account password: ")
            cursor.execute('''INSERT INTO user_details (username, user_vehicle_number, user_vehicle_type, user_card_number, user_pin_of_card) VALUES (?, ?, ?, ?, ?)''', (name, vehicle_no, vehicle_type, card_number, pin_of_card))
            conn.commit()
            print("Your card password is successfully set:")
            print("Your card number is:", card_number, "\nYour card password is:", pin_of_card)
            print("Signup is successful. You can now book your parking space.")
            print("Directing you to the booking page....")
            b.booking(vehicle_no)
    elif log_in == "Login" or log_in == "1":
        card_no_login = input("Enter your card number: ")
        card_no_password = getpass("Enter your Account password:")
        
        cursor.execute('''SELECT username, user_card_number, user_pin_of_card, user_vehicle_type ,user_vehicle_number
                      FROM user_details WHERE user_card_number=?''', (card_no_login,))
        card_info = cursor.fetchone()
        
        if card_info and card_info[2] == card_no_password:
            print("YOU HAVE SUCCESSFULLY LOGGED IN...")
            while (True):
                res = input("Do you want to park new vehicle?(Y/N) :").upper()
                if type(res) == int :
                    print("Invalid Choice !")
                elif res == "Y":
                    print("Select your vehicle type:\n1. Car\n2. Bike\n3. Jeep\n4. Truck")
                    vehicle_type = input("Enter your vehicle type: ").lower()
                    if vehicle_type == "1" or vehicle_type == "car":
                        vehicle_type = "car"
                    elif vehicle_type == "2" or vehicle_type == "bike":
                        vehicle_type = "bike"
                    elif vehicle_type == "3" or vehicle_type == "jeep":
                        vehicle_type = "jeep"
                    elif vehicle_type == "4" or vehicle_type == "truck":
                        vehicle_type = "truck"
                    else : 
                        print("invalid vehicle choice!!")
                    while True :
                        vehicle_no = input("Enter your vehicle number: ")
                        try :
                            if re.match(pattern, vehicle_no):
                                print(f"{vehicle_no} is a valid vehicle number")
                                break
                            else:
                                print(f"{vehicle_no} is not a valid vehicle number")
             
                        except :
                            if len(vehicle_no)>10 :
                                print("invalid vehicle number...")
                            else : 
                                break
                    
                    cursor.execute('''INSERT INTO user_details (username,  user_vehicle_type, user_vehicle_number, user_card_number, user_pin_of_card) VALUES (?, ?, ?, ?, ?)''',(card_info[0], vehicle_type, vehicle_no, card_info[1], card_info[2] ))
                    conn.commit()
                    
                    b.booking(vehicle_no)
                    break
                elif res == "N":
                    vehicle_type = card_info[3]
                    
                    b.booking(card_info[4])
                    break
                else:
                    print("Invalid Choice !")
        else:
            print("Invalid card number or password.")
    cursor.close()
    


       
