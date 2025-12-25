# Importing modules
import random #to generate random roomno.s
import mysql.connector as m #for mysql db connectivity

# Creating connection and cursor objects
con = m.connect(
    host="localhost",
    user="root",
    password="1234",
    database="serenity_lodge"
)
cursor = con.cursor()

# Creating Customers table 
cursor.execute('''
    create table if not exists customers (custid INTEGER PRIMARY KEY, name VARCHAR(50), phoneno VARCHAR(15), address VARCHAR(100), check_in DATE, check_out DATE,
        bill float(10,2)
    );
''')
#Creating Staff table
cursor.execute('create table if not exists staff(staffid integer PRIMARY KEY, name VARCHAR(50));')

#defining main menu signin
#Helps user to login as a customer or staff and perform necessary functions

def signin():
    
    while True:
        print("\n\t\t\t\t--------------------WELCOME TO SERENITY LODGE--------------------------\t\t\t\t")
        print("\t\t\t\t1. Customer Menu")
        print("\t\t\t\t2. Staff Menu")
        print("\t\t\t\t0. Exit")
        choice = int(input("Select an option: "))
        if choice == 1:
            custmenu() #customer's menu
        elif choice == 2:
            login()
            staff_menu() #staff's menu
        elif choice == 0:
            print("THANK YOU FOR VISITING SERENITY LODGE! PLEASE VISIT AGAIN :)")
            print("---------------------------------------------------------------------------------")
            break
        else:
            print("Invalid option..")



# defining customers menu function
# allows user to interact by booking, rstaurant services and make payments
def custmenu():
    while True:
        print("""\n\t\t\t\t---------------------- WELCOME TO SERENITY LODGE ----------------------\t\t\t\t\n 
\t\t\t\t1. Rooms Information
\t\t\t\t2. Booking
\t\t\t\t3. Room Service - Restaurant Menu
\t\t\t\t4. Payment
\t\t\t\t0. Exit
""")
        ch = int(input("Enter your choice: "))
        if ch == 1:
            Rooms_Info()
        elif ch == 2:
            Booking()
        elif ch == 3:
            restaurant()
        elif ch == 4:
            Payment()
        elif ch == 0:
            print("Thank you for visiting Serenity Lodge!")
            print("Please visit again ")
            break
        else:
            print("Invalid choice.")

#detailed info about the room types
def Rooms_Info():

    print("\n------ HOTEL ROOMS INFO ------\n")
    print("                                    ")
    print("1. STANDARD NON-AC")
    print("---------------------------------------------------------------")
    print("Room amenities include: 1 Double Bed, Television, Telephone,")
    print("Double-Door Cupboard, 1 Coffee table with 2 sofas, Balcony, and")
    print("an attached washroom with hot/cold water.\n")
    
    print("2. STANDARD AC")
    print("---------------------------------------------------------------")
    print("Room amenities include: 1 Double Bed, Television, Telephone,")
    print("Double-Door Cupboard, 1 Coffee table with 2 sofas, Balcony,")
    print("Window/Split AC, and an attached washroom with hot/cold water.\n")
    
    print("3. 3-Bed NON-AC")
    print("---------------------------------------------------------------")
    print("Room amenities include: 1 Double Bed + 1 Single Bed, Television,")
    print("Telephone, Triple-Door Cupboard, 1 Coffee table with 2 sofas, 1")
    print("Side table, Balcony with an Accent table with 2 Chairs, and an")
    print("attached washroom with hot/cold water.\n")
    
    print("4. 3-Bed AC")
    print("---------------------------------------------------------------")
    print("Room amenities include: 1 Double Bed + 1 Single Bed, Television,")
    print("Telephone, Triple-Door Cupboard, 1 Coffee table with 2 sofas,")
    print("1 Side table, Balcony, and Window/Split AC.\n")
    
    input("Press Enter to return to the main menu...")

#allows user to book a room by entering required data
def Booking():

    print("\n-------------------- BOOKING ROOMS ----------------------\n")
    while True:
        try:
            cid = int(input("Enter customer ID: "))
            n = input("Name: ")
            p1 = input("Phone No.: ")
            a = input("Address: ")
            check_in = input("Check-In (YYYY-MM-DD): ")
            check_out = input("Check-Out (YYYY-MM-DD): ")
            days_stayed=int(input("Enter the number of days stayed: "))
            bill=0.00

            if check_out <= check_in:
                print("Checkout date must be after Checkin date.")
                continue

            # Insert customer into database
            q = '''
                INSERT INTO customers (custid, name, phoneno, address, check_in, check_out, bill) 
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            '''
            cursor.execute(q, (cid, n, p1, a, check_in, check_out, bill))
            con.commit()
            print("\tCustomer details added successfully.")
            break
        except ValueError:
            print("Invalid input")

    # Room selection
    print("\n----------- SELECT ROOM TYPE -------------")
    print("1. 1-Bed Non-AC")
    print("2. 1-Bed AC")
    print("3. 3-Bed Non-AC")
    print("4. 3-Bed AC")
    print("\tEnter 0 for Room Prices")
    
    while True:
        try:
            ch = int(input("-> "))
            if ch == 0:
                print("""\nRoom Prices:
1. Non-AC - Rs. 3500
2. AC - Rs. 4000
3. 3-Bed Non-AC + Extra Bedding - Rs. 4500
4. 3-Bed AC + Extra Bedding - Rs. 5000\n""")
                ch = int(input("Enter the room type number: "))
            
            if ch == 1:
                room_price = 3500
            elif ch == 2:
                room_price = 4000
            elif ch == 3:
                room_price = 4500
            elif ch == 4:
                room_price = 5000
            else:
                print("Option doesn't match, please reselect.")
                continue
            break
        except ValueError:
            print("Invalid input. ")

    bill=days_stayed*room_price

    # Update the customer's room type and price
    try:
        cursor.execute('''
            update customers set bill = %s WHERE custid = %s
        ''', (bill, cid))
        con.commit()
        print("\tRoom booked successfully ")
        print("----------------------------------------")

        roomno = random.randint(1, 100)  # Generate a random room number
        print("Your room number is:", roomno)
    except Exception:
        con.rollback()
        return

    input("\nPress Enter to return to the main menu...")


#allows to choose items from menu card and order

def restaurant():
    cid=int(input("enter the customer id:"))
    print("\n-------------------- ROOM SERVICE - RESTAURANT MENU -----------------------------\n")
    print("-------------------------------------------------------------------------------------")
    print("                             SERENITY LODGE")
    print("------------------------------------------------------------------------------------")
    print("                                 Menu Card")
    print("-------------------------------------------------------------------------------------")
    print("\n BEVERAGES AND SNACKS                         MAIN COURSE (VEG)                  ")
    print(" --------------------------------------    ------------------------------------------    ")
    print(" 1. Regular Tea ............... 20.00       7. Plain Dosa .................. 70.00    ")
    print(" 2. Masala Tea ................ 25.00       8. Masala Dosa ................. 90.00    ")
    print(" 3. Coffee .................... 30.00       9. Jeera Aloo .................. 90.00    ")
    print(" 4. Cold Drink ................ 40.00       10. Paneer Butter Masala ...... 110.00    ")
    print(" 5. Cheese Burger ............. 70.00       11. Kadhai Paneer ............. 110.00")
    print(" 6. Chicken Burger ............ 90.00")
    print(" MAIN COURSE (NON-VEG)                      RICE                                   ")
    print("---------------------------------    -----------------------------------------------           ")
    print("12. Chicken Handi ............. 220.00    16. Plain Rice ............. 70.00    ")
    print("13. Butter Chicken ............ 250.00    17. Fried Rice ............ 110.00    ")
    print("14. Chicken Khada Masala ...... 280.00    18. Lemon Rice ............ 110.00   ")
    print("15. Tandoori Chicken .......... 300.0                                           ")
    print(" DESSERT")
    print(" ---------------------------------")
    print("19. Vanilla Ice Cream........ 20.00")
    print("20. Brownie................. 70.00")
    print("21. Strawberry Cake ......... 90.00")
    print("22. Chocolate Ice Cream ......35.00")
    print(" Press 0 to end ordering.")

    totalrest = 0.0

    while True:
        try:
            ch = int(input("Enter your choice: (press 0 if no more needed)"))
            if ch == 0:
                break
            elif ch == 1:
                rs = 20.00
            elif ch == 2:
                rs = 25.00
            elif ch == 3:
                rs = 30.00
            elif ch == 4:
                rs = 40.00
            elif ch in [5, 7, 16]:
                rs = 70.00
            elif ch in [6, 8, 9, 21]:
                rs = 90.00
            elif ch in [10, 11, 17, 18]:
                rs = 110.00
            elif ch == 12:
                rs = 220.00
            elif ch == 13:
                rs = 250.00
            elif ch == 14:
                rs = 280.00
            elif ch == 15:
                rs = 300.00
            elif ch == 19:
                rs = 20.00
            elif ch == 20:
                rs = 70.00
            elif ch == 21:
                rs = 90.00
            elif ch == 22:
                rs = 35.00
            else:
                print("Invalid ")
                continue

            totalrest += rs
            
        except ValueError:
            print("Invalid ")

    print("\n-------------------- YOUR RESTAURANT BILL --------------------")

    print("Total Restaurant Bill: Rs.", totalrest)
    
    input("Press Enter to return to the main menu...")

#allows to pay using different modes, generates bill
def Payment():
    print("               p a y m e n t   p r o c e s s i n g    ...       ")
    print("                                                           ")
    cust_id = int(input("Enter customer ID for payment: "))
    print("Mode of payment:")
    print("1. Cash")
    print("2. Card")
    print("3. UPI/PayTM")
    l=int(input("Enter choice: "))
    print("-----------------------------------------------------------")

    print("------------------HOTEL SERENITY LODGE-----------------------")
    print("-------------------------------------------------------------")
    cursor.execute("select name from customers where custid= %s",(cust_id, ))
    name = cursor.fetchone()[0]
    print("Name: ",name)
    cursor.execute("select phoneno from customers where custid= %s",(cust_id, ))
    phone=cursor.fetchone()
    if phone:
        print("Phone Number: ",phone[0])

    print("Total bill:")
    cursor.execute("SELECT bill FROM customers WHERE custid = %s", (cust_id,))
    bill = cursor.fetchone()
    for i in bill:
        print(i)
    print("--------------------------THANK YOU!!------------------------")
    print("-----------------HOPE YOU HAD A WONDERFUL STAY---------------")
    print("-------------------V I S I T   A G A I N :)------------------")
    print("\n\n")
    print("Leave a feedback:")
    feed=input("")

def login():
    sid=int(input("Enter staff id: "))
    n=input("Enter Staff name: ")
    q="insert into staff(staffid,name) values (%s,%s);"
    cursor.execute(q,(sid,n))
    con.commit()
    print("staff added successfully!")
    
    
    
#defining staff menu function
#allows to add, update display and search customers based on their customer id
def staff_menu():
    while True:
        print("""\n\t\t\t\t---------------------- STAFF MENU ----------------------\t\t\t\t\n 
\t\t\t\t1. Add Customer
\t\t\t\t2. Update Customer
\t\t\t\t3. Display All Customers
\t\t\t\t4. Search Customer
\t\t\t\t0. Exit
""")
        ch = int(input("Enter your choice: "))
        if ch == 1:
            addcust()
        elif ch == 2:
            updatecust()
        elif ch==3:
            displayall()
        elif ch==4:
            searchcust()
        elif ch == 0:
            print("Exiting staff menu.")
            break
        else:
            print("Invalid ")

#displays all customers
def displayall():
    print("---------------------SERENITY LODGE CUSTOMERS---------------")
    cursor.execute("select * from customers;")
    rec=cursor.fetchall()
    for r in rec:
        print(r)

#adds customer 
def addcust():
    print("\n------------ ADD CUSTOMER ------------\n")
    try:
        cid = int(input("Enter customer ID: "))
        n = input("Name: ")
        p1 = input("Phone No.: ")
        a = input("Address: ")
        check_in = input("Check-In (YYYY-MM-DD): ")
        check_out = input("Check-Out (YYYY-MM-DD): ")

        if check_out <= check_in:
            print("Check-Out date must be after Check-In date.")
            return

        q = '''
            INSERT INTO customers (custid, name, phoneno, address, check_in, check_out, bill) 
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        '''
        cursor.execute(q, (cid, n, p1, a, check_in, check_out, 0.00))
        con.commit()
        print("Customer added successfully.")
    except Exception:
        print("ERROR!!")

#updates existing customer
def updatecust():
    print("\n------------ UPDATE CUSTOMER ------------\n")
    cid = int(input("Enter customer ID to update: "))
    cursor.execute("SELECT * FROM customers WHERE custid = %s", (cid,))
    customer = cursor.fetchone()

    if customer:
             
        n = input("New Name : ")
        p1 = input("New Phone No.: ") 
        a = input("New Address: ")

        q = '''update customers set name = %s, phoneno = %s, address = %s WHERE custid = %s
        '''
        cursor.execute(q, (n, p1, a, cid))
        con.commit()
        print("Customer details updated successfully.")
    else:
        print("Customer ID not found.")

#searches customer based on customer id
def searchcust():
    print("\n------------------ SEARCH CUSTOMER -------------------\n")
    print("                                                          ")
    cid = int(input("Enter customer ID to search: "))

    cursor.execute("select * from customers WHERE custid = %s", (cid,))
    cust = cursor.fetchone()

    if cust:
        print(cust)
    else:
        print("Customer ID not found.")


signin() #calling main menu

            
