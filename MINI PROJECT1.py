import re
from datetime import date
from datetime import datetime
import time
import sqlite3
conn = sqlite3.connect("pm.db")
c = conn.cursor()




c.execute("PRAGMA foreign_keys = ON")
c.execute("""
CREATE TABLE IF NOT EXISTS Customer_account(
    id INTEGER PRIMARY KEY AUTOINCREMENT ,
    Name TEXT ,
    Date_of_birth TEXT ,
    Mobile_no TEXT ,
    User_name TEXT UNIQUE,
    Password TEXT ,
    Balance REAL DEFAULT 0.0,
    Block_code INTEGER DEFAULT 0,
    Account_opening_dt TEXT,
    Loan_status TEXT,
    Notification TEXT
);
""")
c.execute("""
CREATE TABLE IF NOT EXISTS Transactions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    Customer_id INTEGER NOT NULL,
    Deposit_transactions REAL,
    Withdrawal_transactions REAL,
    Date_of_transaction TEXT,
    Date_id TEXT,
    FOREIGN KEY(Customer_id) REFERENCES Customer_account(id)
);
""")
conn.commit()

c.execute("""
CREATE TABLE IF NOT EXISTS Loan(
    Loan_id INTEGER PRIMARY KEY AUTOINCREMENT,
    Loan_amount REAL,
    EMI REAL,
    Tenure INTEGER,
    Interest_rate REAL,
    Notification TEXT NULL,
    Applied_customer_id INTEGER NULL
);
""")
conn.commit()


def customer_registration():
    while True:#usernamee

        print("\n-------------{}---------------")
        print("hint:")
        print("1.Enter user_name(ex: ARUNS5")
        print("2.Total 6 characters")
        print("3.At least 1 digit")
        print("-------------{}---------------")
        xy = input("\nEnter User Name : ")
        p = r'\b[a-zA-Z]{5}[0-9]{1}\b'
        match = re.match(p, xy)
        if  match:
            pass
        elif not match:
            print("Invalid format! Please try again.")
            continue
        try:
            c.execute("""
            INSERT INTO Customer_account(User_name)
            VALUES (?);
            """, (xy,))
            conn.commit()
            break
        except sqlite3.IntegrityError:
            print("\nUser Name Already Exist!Try again!")
    while True:#password
        print("\n----------------{}------------------")
        print("             Enter password")
        print("hint:")
        print("1.8 characters")
        print("2.At least 1 digit")
        print("3.At least 1 special character")
        print("----------------{}------------------")

        z = input("   Enter password = ")
        sc = input("   Confirm Password= ")
        zx = r'^[a-zA-Z]{6}[0-9][!@#$%^&*()]$'
        matched = re.match(zx, z)
        if matched:
            if matched[0] == sc:
                if matched[0] == sc:
                    break
            else:
                print("\n   Password not matching! please try again")
        else:
            print("\n   Password format is incorrect! please try again ex: arunps3@")
    while True:#mobile number
        while True:
            mbl=input("Enter your 10 digit mobile number: ")
            mh=r'\b[0-9]{10}\b'
            mk=re.match(mh,mbl)
            if mk:
                break
            else:
                print("invalid number!try again")
        xyy = input("Enter your full name: ")
        pk = date.today().strftime("%d-%m-%y")
        break
    while True: #date of birth
        udt = input("Enter your date of birth(DD/MM/YYYY):  ")
        qh = r'\b[0-9]{2}/[0-9]{2}/[0-9]{4}\b'
        k = re.match(qh, udt)
        if k:
            break
        else:
            print("invalid format!try again")
    c.execute("""
    UPDATE Customer_account SET Name=?, Date_of_birth=?,Mobile_no=?,Password=?,Balance=?,Block_code=?,Account_opening_dt=?
    WHERE User_name=?""",(xyy,udt,mbl,z,0.00,0,pk,xy))
    conn.commit()
    print("---------------------------{}--------------------------o")
    print(f"|{xyy} you have registered your account successfully   |")
    print("---------------------------{}--------------------------o")
    print("\n------------------------------------<>-------------------------------------------")
    print(f'    Password saved!! Your password is: {z}  save for future reference!')
    print("------------------------------------<>-------------------------------------------")

def view_account_details_manager(x):
    c.execute("SELECT * FROM Customer_account WHERE id=?",(x,))
    dtls = c.fetchall()
    if dtls:
        for i in dtls:
            print("\n-------------------<>------------------------")
            print("         DETAILS OF CUSTOMER             ")
            print("-------------------<>------------------------")

            print(f'<>ID          :{i[0]}')
            print(f'<>NAME        :{i[1]}')
            print(f'<>DOB         :{i[2]}')
            print(f'<>MOB         :{i[3]}')
            print(f'<>USERNAME    :{i[4]}')
            print(f'<>PASSWORD    :{i[5]}')
            print(f'<>BALANCE     :{i[6]}')
            print(f'<>BlOCK CODE  :{i[7]}')
            print(f'<>Ac O/P DATE :{i[8]}')

    else:
        print("\n+-----------------+")
        print("|  NO DATA FOUND! |")
        print("+-----------------+")
        return

def view_account_details_customer(x):
    c.execute("SELECT * FROM Customer_account WHERE id=?", (x,))
    dtls = c.fetchall()
    if dtls:
        for i in dtls:
            print("-------------------<>------------------------")
            print("         DETAILS OF CUSTOMER             ")
            print("-------------------<>------------------------")

            print(f'<>ID          :{i[0]}')
            print(f'<>NAME        :{i[1]}')
            print(f'<>DOB         :{i[2]}')
            print(f'<>MOB         :{i[3]}')
            print(f'<>BALANCE     :{i[6]}')
            print(f'<>Ac O/P DATE :{i[8]}')

    else:
        print("+-----------------+")
        print("|  NO DATA FOUND! |")
        print("+-----------------+")
        return
def view_all_customers():
    c.execute("SELECT * FROM Customer_account")
    dtls = c.fetchall()

    if dtls:

        print("\nO-------------------------------------------------------------------------------------------------------O")
        print("|                                        CUSTOMERS                                                      |")

        print("O-------------------------------------------------------------------------------------------------------0")

        print("|   ID   |      NAME        |      MOBILE        |     USER NAME      |      BLOCK CODE                 |")
        print("o--------o------------------o--------------------o--------------------o---------------------------------o")


        for i in dtls:
            ID = i[0]
            NAME = i[1] if i[1] is not None else " "
            MOBILE = i[3] if i[3] is not None else " "
            USERNAME = i[4] if i[4] is not None else " "
            BLOCK_CODE = i[7] if i[7] is not None else " "

            print(f"| {ID:>6} | {NAME:>16} | {MOBILE:>18} | {USERNAME:>18} | {BLOCK_CODE:>31} |")

        print("+-------------------------------------------------------------------------------------------------------+")


    else:
        print("\n+------------------<>------------------+")
        print("| No Data Found!                        |")
        print("+-------------------<>------------------+")



def view_loans_available(x):
    c.execute("SELECT * FROM Loan ")
    dtls=c.fetchall()
    if dtls:
        print("\n+----------------------<>----------------------------------<>----------------------------+")
        print("|                           Loans Available For You                                      |")
        print("+----------------------<>----------------------------------<>----------------------------+")
        for i in dtls:
            print(f'LOAN ID:{i[0]} LOAN AMOUNT:{i[1]} EMI{i[2]} TENURE:{i[3]} INTEREST:{i[4]} ')
    else:
        print("\n+------------------<>------------------+")
        print("| sorry! no loans available for you!     |")
        print("+-------------------<>------------------+")

    while True:
        try:
            print("\n+------------<>------------+")
            print("|       Options            |")
            print("+------------<>------------+")
            print("|1.Apply For Loan          |")
            print("|2.Back to previous        |")
            print("|3.Log Out                 |")
            print("+--------------------------+")
            dn = int(input("\n Enter option: "))
            if dn == 1:
                apply_loan(x)
                break
            elif dn == 2:
                user_menu(x)
                break
            elif dn == 3:
                user_menu(x)

            elif dn == 3:
                exit()


            else:
                print("\n-------------<>-------------")
            print("  Enter a valid input !")
            print("-------------<>-------------")

        except ValueError:
            print("\n-------------<>-------------")
            print("Invalid enter valid option")
            print("\n-------------<>-------------")


def apply_loan(x):
    mn = int(input("Which LOAN ID Are You Applying For: "))
    c.execute("UPDATE Loan SET Notification='APPLIED' WHERE loan_id=?", (mn,))
    c.execute(f"UPDATE Loan SET Applied_customer_id={x} WHERE loan_id=?", (mn,))
    conn.commit()
    print("\n-----------------<>----------------------")
    print("You have applied for loan successfully!")
    print("-----------------<>----------------------")
    print()
    while True:
        try:
            print("\n+------------<>------------+")
            print("|       Options            |")
            print("+------------<>------------+")
            print("|    1.Back to previous    |")
            print("|    2.Main Menu           |")
            print("|    3.Log Out             |")
            print("-------------<>-------------")
            dn=int(input("\n Enter option: "))

            if dn == 1:
                view_loans_available(x)
                break
            elif dn == 2:
                user_menu(x)
                break
            elif dn == 3:
                exit()
            else:
                print("\n-------------<>-------------")
                print("  Enter a valid input !")
                print("-------------<>-------------")
                print()
        except ValueError:
            print("Invalid ! Enter Valid Input")

def block_account():
    view_all_customers()
    x=int(input("\nENTER CUSTOMER ID TO MODIFY"))
    c.execute ("SELECT * FROM Customer_Account WHERE id=?", (x,))
    hj = c.fetchone()
    if hj:
        pass
    else:
        print(f"\nCustomer Account ID {x} does not exist!")
        return
    print("\n1. BLOCK CUSTOMER")
    print("2. UNBLOCK CUSTOMER")

    bb = int(input("\nEnter CODE ID: "))
    if bb == 1:
        c.execute(
            "UPDATE Customer_account SET Block_code=1 WHERE id=?",
            (x,)
        )
        conn.commit()
        c.execute("""

        UPDATE Customer_account SET Notification='Account is blocked suspicious transactions
        have occurred in your account please contact manager' WHERE id=?
        """, (x,))
        conn.commit()
        time.sleep(2)

        print(f'\nAcccount ID {x} is blocked successfully!')
        time.sleep(3)
        manager_options_back()



    elif bb == 2:
        c.execute(
            "UPDATE Customer_account SET Block_code=0 WHERE id=?",
            (x,)
        )
        conn.commit()
        c.execute("""
        UPDATE Customer_account SET Notification='Account is unblocked transactions' WHERE id=?
        """, (x,))
        conn.commit()
        print(f'Acccount ID {x} is Unblocked successfully!')
        time.sleep(3)
        manager_options_back()


    else:
        print("Invalid option")
        time.sleep(2)
        manager_options_back()

def loan_update():
    print("\n---LOAN SECTION-----")
    amnt = int(input("\nEnter loan amount: "))
    emi = int(input("Enter EMI: "))
    tnr = int(input("Enter TNR: "))
    T = tnr / 12
    t_amnt = emi * tnr
    d_amnt = t_amnt - amnt
    intr_amnt = (d_amnt * 100) / (amnt * T)

    c.execute("""
        INSERT INTO Loan(Loan_amount,EMI,Tenure,Interest_rate)
        VALUES (?,?,?,?);
        """,(amnt,emi,tnr,intr_amnt))
    conn.commit()
    print()
    print("\n LOAN UPDATED SUCCESSFULLY!")
    print()
    manager_options_back()

def customer_options_back(x):
    print("+-------------------------------------+")
    print("|      1. Back to previous            |")
    print("|      2. Main Function               |")
    print("|      3. Log Out                     |")
    print("+-------------------------------------+")
    while True:
        try:
            ch = int(input("\nEnter your choice(1|2|3)="))
            if ch == 1:
                user_menu(x)
                break
            elif ch == 2:
                main_menu()
                break
            elif ch == 3:
                time.sleep(4)
                print("Successfully Logged Out")
                exit()
            else:
                print("/n+----------------------------------------------+")
                print("| Invalid Input ! Please Enter Option 1|2|3    |")
                print("+----------------------------------------------+")
        except ValueError:
            print("/n+----------------------------------------------+")
            print("| Invalid input ! Please Enter Option 1|2|3    |")
            print("+----------------------------------------------+")


def manager_options_back():
    print("+-------------------------------------+")
    print("|      1. Back to previous            |")
    print("|      2. Main Function               |")
    print("|      3. Log Out                     |")
    print("+-------------------------------------+")
    while True:
        try:
            ch = int(input("\nEnter your choice(1|2|3)="))
            if ch == 1:
                manager_menu()
                break
            elif ch == 2:
                main_menu()
                break
            elif ch == 3:
                time.sleep(4)
                print("Successfully Logged Out")
                exit()
            else:
                print("/n+----------------------------------------------+")
                print("| Invalid Input ! Please Enter Option 1|2|3    |")
                print("+----------------------------------------------+")
        except ValueError:
            print("/n+----------------------------------------------+")
            print("| Invalid input ! Please Enter Option 1|2|3    |")
            print("+----------------------------------------------+")

def check_notification_customer(x):
    c.execute("SELECT Notification FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    print(" +----------------------------------------------------------+")
    print(f"| Your Account is {z} now!                                 |")
    print(" +----------------------------------------------------------+")
    time.sleep(3)
    user_menu(x)
    return
# def transfer_funds(x):
#     c.execute("SELECT Block_code FROM Customer_account WHERE id=?", (x,))
#     code = c.fetchone()
#     zh = code[0]
#     if zh == 1:
#         print("\n-----------------------<>----------------------------")
#         print(" Account is blocked! Please contact branch manager ")
#         print("-----------------------<>----------------------------")
#         user_menu(x)
#         return
#     else:
#
#
#     c.execute("SELECT  Balance FROM Customer_account WHERE id=?", (x,))
#     cnn = c.fetchone()
#     k = cnn[0]
#     print("\n------------ Fund Transfer ----------------")
#
#     while True:
#         try:
#             ent = int(input("\nEnter beneficiary Customer ID: "))
#             amt = float(input("Enter amount to transfer: "))
#             if ent <= 0:
#                 print("Invalid Beneficiary Customer ID")
#                 continue
#             elif ent == x:
#                 print("You are unable to send money to yourself!")
#                 continue
#             elif amt <= 0:
#                 print("Please enter a valid amount!")
#                 continue
#             if amt > k:
#                 print("Your account balance is insufficient!")
#                 continue
#             c.execute("SELECT Balance FROM Customer_account WHERE id=?", (ent,))
#             mnn = c.fetchone()
#             nm = mnn[0]
#
#             if nm is None:
#                 print(f"There is no Beneficiary Customer {ent}!")
#                 continue
#
#             rbt = nm[0]
#
#             try:
#                 c.execute("BEGIN")
#
#                 c.execute(
#                     "UPDATE Customer_account SET Balance=? WHERE id=?",
#                     (sender_balance - amt, x)
#                 )
#
#                 c.execute(
#                     "UPDATE Customer_account SET Balance=? WHERE id=?",
#                     (receiver_balance + amt, ent)
#                 )
#
#                 conn.commit()
#
#                 print("\n +----------------------------------+")
#                 print(" |  Fund Transfer Successful!       |")
#                 print(" +----------------------------------+")
#                 user_menu(x)
#                 break
#
#             except ValueError:
#                 print("\ninvalid input")




def transfer_funds(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    if z == 1:
        print("\n-----------------------<>----------------------------")
        print(" Account is blocked! Please contact branch manager ")
        print("-----------------------<>----------------------------")
        return
    else:
        pass

    c.execute("SELECT Balance FROM Customer_account WHERE id=?", (x,))
    z = c.fetchone()
    k = z[0]
    # c.execute("SELECT id FROM Customer_account")
    # mj=c.fetchall()



    ent = int(input("\nEnter beneficiary Customer ID: "))
    amt = float(input("\nEnter amount to transfer: "))
    c.execute("SELECT * FROM Customer_account WHERE id=?", (ent,))
    hm = c.fetchone()
    c.execute("SELECT Balance FROM Customer_account WHERE id=?", (ent,))
    nm = c.fetchone()
    kl=nm[0]
    # if ent == :
    #     continue
    # elif ent != hm[0]:
    #     print("Invalid Beneficiary Customer ID")


    while True:
        try:
            if hm is None:
                print("\n +>------------------o------------------------<")
                print(f'  There is no Beneficiary Customer {ent}!')
                print(" >------------------o-----------------------<")
                user_menu(x)
                break
            elif ent==x:
                print("\n o---------------------------------------------o")
                print(" You Are Unable to Send Money Yourself!")
                print("o---------------------------------------------o")
                break
            elif amt < 0:
                print("\n +----------------------------------+")
                print(f' |  Please Enter Valid Amount!      |')
                print(" +----------------------------------+")
            elif amt<k and ent!=x:
                mn = k - amt
                c.execute("UPDATE Customer_account SET Balance=? WHERE id=? ", (mn, x))
                conn.commit()
                rbt=amt+kl
                c.execute("UPDATE Customer_account SET Balance=? WHERE id=? ", (rbt, ent))
                conn.commit()
                print("\n +----------------------------------+")
                print(f' |  Fund Transfer Successful!       |')
                print(" +----------------------------------+")
                user_menu(x)
                break
            elif amt > k:
                print("\n +-----------------------------------------+")
                print(f' |  Your Account balance is insufficient! |')
                print(" +----------------------------------------+")
        except ValueError:
            print("\n +----------------------------------+")
            print(f' |  Please Enter Valid Amount!      |')
            print(" +----------------------------------+")






def check_balance(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    if z == 1:
        print("\n-----------------------<>----------------------------")
        print(" Account is blocked! Please contact branch manager ")
        print("-----------------------<>----------------------------")
        customer_blocked_options(x)

    else:
        pass


    c.execute("SELECT Balance FROM Customer_account WHERE id=?",(x,) )
    z = c.fetchone()

    bl=z[0]

    print()
    print("-----------------------------------")
    print(f'\nYour Current Balance is {bl} Rs')
    print("-----------------------------------")

def deposit(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    if z == 1:
        print("\n-----------------------<>----------------------------")
        print(" Account is blocked! Please contact branch manager ")
        print("-----------------------<>----------------------------")
        customer_blocked_options(x)

    else:
        pass

    while True:
        try:
            amt = float(input("\nEnter amount to deposit: "))
            if amt>0:
                c.execute("SELECT Balance FROM Customer_account WHERE id=?", (x,))
                n=c.fetchone()
                balance=n[0]
                z = balance + amt
                c.execute("UPDATE Customer_account SET Balance=? WHERE id=? ", (z, x))
                conn.commit()
                print()
                print("----------------------------------")
                print(f'your account is credited by Rs {amt} /-')
                print("----------------------------------")
                pyy = datetime.now().strftime("%d-%m-%y %H:%M:%S")
                dts = date.today().strftime("%d-%m-%Y")

                c.execute("""
                    INSERT INTO Transactions(Customer_id,Deposit_transactions,Date_of_transaction, Date_id)
                    VALUES (?,?,?,?);
                    """, (x, amt, pyy, dts))
                conn.commit()
                break
            else:
                print("\nEnter amount above zero !")

        except ValueError:
            print("\n please enter valid amount!")
    user_menu(x)


def withdrawal(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?",(x,))
    code= c.fetchone()
    z=code[0]
    if z==1:
        print("\n-----------------------<>----------------------------")
        print(" Account is blocked! Please contact branch manager ")
        print("-----------------------<>----------------------------")
        customer_blocked_options(x)

    else:
        pass
    while True:
        try:



            m=float(input("\nEnter amount to withdraw: "))
            c.execute("SELECT Balance FROM Customer_account WHERE id=?", (x,))
            d=c.fetchone()
            mn=d[0]
            if mn>m :
                z = mn - m
                c.execute("UPDATE Customer_account SET Balance=? WHERE id=?", (z, x))
                conn.commit()

                dts = date.today().strftime("%d-%m-%y")

                c.execute("""
                INSERT INTO Transactions(Customer_id,Withdrawal_transactions, Date_id)
                VALUES (?,?,?);
                """,(x,m,dts))
                conn.commit()
                print()
                print("\n +----------------------------------+")
                print(f' | Rs {m}/- withdrawn successfully! |')
                print(" +----------------------------------+")
                user_menu(x)
                break
            elif m>mn:
                print("\n +----------------------------------+")
                print(f' |Your Balance is not sufficient!   |')
                print(" +----------------------------------+")
            elif m<0:
                print("\n +----------------------------------+")
                print(f' |Amount cannot be negative!        |')
                print(" +----------------------------------+")
        except ValueError:
            print("\n +----------------------------------+")
            print(f' |  Please Enter Valid Amount!      |')
            print(" +----------------------------------+")



def transactions_details_all(x):
    c.execute("SELECT * FROM Transactions WHERE Customer_id=? ", (x,))
    dtls = c.fetchall()
    if dtls:
        print("+----------------------<>----------------------------------<>----------------------------+")
        print("|                           Transaction Details                                          |")
        print("+----------------------------------------------------------------------------------------+")
        print("|       DEPOSIT                 WITHDRAWAL                        DATE OF TRANSACTION    |")
        print("+----------------------------------------------------------------------------------------+")
        for i in dtls:
            DEPOSIT=i[2]if i[2] is not None else " "
            WITHDRAWAL=i[3]if i[3] is not None else" "
            DOT=i[5] if i[5] is not None else " "
            print(f'| {DEPOSIT:>15}      |    {WITHDRAWAL:>15}               |    {DOT:>15}           |')
            print("O----------------------O----------------------------------O------------------------------0")

    else:
        print("\n+------------------<>------------------+")
        print("| No Transactions Found!                |")
        print("+-------------------<>------------------+")


    # c.execute("""
    # SELECT id, Customer_id, Deposit_transactions, Withdrawal_transactions,
    #        Date_of_transaction, Date_id
    # FROM Transactions
    # WHERE Customer_id=?
    # """, (x,))
    #
    # for i in c.fetchall():
    #     print(i)

def transactions_details_by_date(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    if z == 1:
        print("\n-----------------------<>----------------------------")
        print(" Account is blocked! Please contact branch manager ")
        print("-----------------------<>----------------------------")
        customer_blocked_options(x)
    else:
        pass
    a=input("\nEnter transaction details start from (DD-MM-YYYY): ")
    b=input("Enter transaction details till (DD-MM-YYYY): ")
    c.execute("""
        SELECT Deposit_transactions, Withdrawal_transactions, Date_id
        FROM Transactions
        WHERE Customer_id=? AND Date_id BETWEEN ? AND ?
        """, (x, a, b))

    q=c.fetchall()
    if q:
        for m,n,o in q:
            if m and o:
                print(f'Deposit : {q[0]} on {q[2]}')
            else:
                print(f'withdrawal : {q[1]} on {q[2]}')
    else:
        print("transaction details not found")

    print(dtls[5])
    print(dtls[6])


def view_loan_applied_customers():
    lon=(int(input("Loan status of loan_id :")))
    c.execute("SELECT * FROM Loan WHERE Loan_id=?", (lon,))
    dtls = c.fetchone()
    if dtls:
        print(f'customer {dtls[6]} Applied')
        view_account_details(lon)
    else:
        print("not yet")
    manager_menu()
def delete_loans():
    try:
        bv = int(input("Enter Loan ID to Delete: "))

        c.execute("SELECT * FROM Loan WHERE Loan_id=?", (bv,))
        if c.fetchone() is None:
            print("Loan ID not found!")
            return
        c.execute("DELETE FROM Loan WHERE Loan_id=?", (bv,))
        conn.commit()
        print("Loan deleted successfully!")
    except ValueError:
        print("Please enter a valid numeric Loan ID")
    manager_menu()
def accept_reject_loans(x):
    mn = int(input("Which customer id are you accepting reject loans?: "))
    if mn == 1:
        c.execute("UPDATE Customer_account SET Loan_status='ACCEPTED' WHERE id=?", (mn,))
        conn.commit()
    elif mn == 2:

        c.execute(f"UPDATE Customer_account SET Loan_status='REJECTED' WHERE id=?", (mn,))

    while True:
        try:
            print("\n+------------<>------------+")
            print("|       Options            |")
            print("+------------<>------------+")
            print("|    1.Back to previous    |")
            print("|    2.Main Menu           |")
            print("|    3.Log Out             |")
            print("-------------<>-------------")
            dn=int(input("\n Enter option: "))

            if dn == 1:
                manager_menu()
            elif dn == 2:
                main_menu()
            elif dn == 3:
                exit()
            else:
                print("\n-------------<>-------------")
                print("  Enter a valid input !")
                print("-------------<>-------------")
                print()
        except ValueError:
            print("Invalid ! Enter Valid Input")



def manager_menu():
    while True:
        try:
            print("\n╔══════════════════════════════════════╗")
            print("║           MANAGER  MENU              ║")
            print("╠══════════════════════════════════════╣")
            print("║ 1. View Account Details              ║")
            print("║ 2. Block / Unblock Account           ║")
            print("║ 3. Update New Loan                   ║")
            print("║ 4. Transaction Details of Customer   ║")
            print("║ 5. Update Customer Loan Status       ║")
            print("║ 6. Delete Loans                      ║")
            print("║ 7. Accept / Reject Loans             ║")
            print("║ 8. Log Out                           ║")
            print("╚══════════════════════════════════════╝")


            opt=int(input("\n ENTER OPTION    : "))


            if opt==1:
                x = int(input("\nEnter customer ID to view : "))
                view_account_details_manager(x)
            elif opt==2:
                block_account()
            elif opt==3:
                loan_update()
            elif opt==4:
                x = int(input("\nEnter customer ID to modify : "))
                transactions_details_all(x)
            elif opt==5:
                view_loan_applied_customers()
            elif opt==6:
                delete_loans()
            elif opt==7:
                accept_reject_loans()
            elif opt==8:
                exit(0)
            else:
                print("\nO----------------------------------------------------------------------O")
                print("| Invalid Input ! Please Enter Option 1|2|3|4|5|6|7|8|9                |")
                print("O----------------------------------------------------------------------O")
        except ValueError:
            print("\nO----------------------------------------------------------------------O")
            print("| Invalid Input ! Please Enter Option 1|2|3|4|5|6|7|8|9                |")
            print("O----------------------------------------------------------------------O")

def manager_login():
    manager_user = "admin"
    manager_pass = "12345"

    while True:
        try:
            prr=input("\nENTER ADMIN USER NAME    : " )

            prs=input("Enter Admin password: ")
            if manager_user==prr and manager_pass==prs:
                print("o-----------------------------------o")
                print("| Authentication Successful !!!     |")
                print("o-----------------------------------o")
                break
            else:
                print("\no-----------------o")
                print("|   Invalid       |")
                print("o-----------------o")
        except ValueError:
            print("\nError")

    manager_menu()

def user_login():

    while True:
        namee=input("\nENTER YOUR USER NAME : ")
        passw=input("ENTER YOUR PASSWORD: ")
        c.execute("SELECT * FROM Customer_account WHERE User_name=? AND Password=?",(namee,passw))
        dtls=c.fetchone()
        if dtls:
            user_id=dtls[0]
            print("\n--------      -<>-     -------------")
            print("       Login Successful!")
            print("--------      -<>-     -------------")
            user_menu(user_id)
            break
        else:
            print("\ninvalid credentials!")
            while True:
                try:

                    print("\n1.Try again")
                    print("2.Back to main menu")
                    print("3.Exit")
                    mn=int(input("\nEnter your choice(1|2|3)= "))
                    if mn==1:
                        user_login()
                    elif mn==2:
                        main_menu()
                    elif mn==3:
                        exit()
                except ValueError:
                    print("Invalid choice enter option 1|2|3")


def user_menu(x):
    while True:
        try:
            print("\n╔══════════════════════════════════════╗")
            print("║              USER MENU               ║")
            print("╠══════════════════════════════════════╣")
            print("║ 1. Check Balance                     ║")
            print("║ 2. Deposit Account                   ║")
            print("║ 3. Withdraw Account                  ║")
            print("║ 4. Transaction Details               ║")
            print("║ 5. Transfer Fund                     ║")
            print("║ 6. View / Apply Loan                 ║")
            print("║ 7. Back to Main Menu                 ║")
            print("║ 8. View Account Details              ║")
            print("║ 9. Loans Available For Me            ║")
            print("║10. Logout                            ║")
            print("╚══════════════════════════════════════╝")


            ch=int(input("\nEnter your choice 1|2|3|4|5|6|7|8|9= "))
            if ch==1:
                check_balance(x)
                break
            elif ch==2:
                deposit(x)
                break
            elif ch==3:
                withdrawal(x)
                break
            elif ch==4:
                transactions_details_all(x)
                break
            elif ch==5:
                transfer_funds(x)
                break
            elif ch==6:
                view_and_apply_for_loan(x)
                break
            elif ch==7:
                main_menu()
                break
            elif ch==8:
                view_account_details_customer(x)
                break
            elif ch==9:
                view_loans_available(x)
                break
            elif ch==10:
                exit(0)
            else:
                print("\nO----------------------------------------------------------------------O")
                print("| Invalid Input ! Please Enter Option 1|2|3|4|5|6|7|8|9                |")
                print("O----------------------------------------------------------------------O")

        except ValueError:
            print("\nO------------------------------------------------------------------------O")
            print("| Invalid Input ! Please Enter Option 1|2|3|4|5|6|7|8|9|                 |")
            print("O------------------------------------------------------------------------O")


def main_menu():
    print("\n╔══════════════════════════════════════╗")
    print("║        BANK MANAGEMENT SYSTEM        ║")
    print("╠══════════════════════════════════════╣")
    print("║ 1. Manager Login                     ║")
    print("║ 2. Customer Login                    ║")
    print("║ 3. New Customer Registration         ║")
    print("║ 4. Exit                              ║")
    print("╚══════════════════════════════════════╝")
    while True:
        try:
            ch=int(input("\nENTER YOUR CHOICE[1|2|3|4]= "))
            if ch==1:
                manager_login()
            elif ch==2:
                user_login()
                break
            elif ch==3:
                customer_registration()
                break
            elif ch==4:
                exit()
            else:
                print("\n+----------------------------------------------+")
                print("| Invalid Input ! Please Enter Option 1|2|3|4  |")
                print("+----------------------------------------------+")

        except ValueError:
            print("\n+----------------------------------------------+")
            print("| Invalid Input ! Please Enter Option 1|2|3|4  |")
            print("+----------------------------------------------+")


main_menu()



