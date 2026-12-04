"""
Author        : Shreyas Arun
Class         : XII 'A' (PCM)
Roll No.      : 33
Project Topic : Driving Licence System
Session       : 2026-2027
School        : DAV Public School, Khagaul
Published on  : 4th November , 2026
Purpose       : Educational Purpose

"""
# DATABASE CONNECTIVITY

import pymysql
from datetime import date

con = pymysql.connect(
    host="localhost",
    user="root",
    password="billionaire", # password of your own system lol
    database="Driving_Licence_Database"
)

cur = con.cursor()

# MAIN MENU

while True:

    print()
    print("="*65)
    print("|                      🚘 DRIVING LICENCE SYSTEM                |")
    print("="*65)
    print("| 1.| Licence Registration                                      | ")
    print("| 2.| Update Record                                             | ")
    print("| 3.| Delete Record                                             | ")
    print("| 4.| Report                                                    | ")
    print("| 0.| Exit                                                      | ")
    print("="*65)


    print()
    n = int(input("Enter your choice (0-4): "))
    print()

# LICENCE REGISTRATION

    if n == 1:

        print("\n--- 📝 LICENCE REGISTRATION ---\n")

        dlno = input("Enter Driving Licence Number: ")

        cur.execute(
            "SELECT * FROM driving_licence WHERE dl_no=%s",
            (dlno,)
        )

        if cur.fetchone() is not None:
            print("⚠️  Licence Number already exists!\n")

        else:
            name = input("Enter Name: ")
            fnm = input("Enter Father's Name: ")
            address = input("Enter Address: ")
            bg = input("Enter Blood Group: ")
            dob = input("Enter Date of Birth (YYYY-MM-DD): ")

            issue_dt = date.today()
            valid_dt = date(issue_dt.year + 15,
                            issue_dt.month, issue_dt.day)

            cur.execute(
                """INSERT INTO driving_licence
                (dl_no, Name, FName, Address, BG, DOB, Issue_date, Valid_date)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
                (dlno, name, fnm, address, bg, dob, issue_dt, valid_dt)
            )

            con.commit()

            print("\n✅ Record Inserted Successfully!")
            print("- Issue Date:", issue_dt)
            print("- Valid Until:", valid_dt)

# RECORD UPDATION

    elif n == 2:
        
        dlno = input("Enter Licence Number to be updated: ")
        print()
        cur.execute(
            "SELECT * FROM driving_licence WHERE dl_no=%s",
            (dlno,)
        )

        data = cur.fetchone()

        if data is None:
            print(" ⚠️  Licence Number does not exist!")

        else:
            print("Current Name:", data[1])
            print("Current Father's Name:", data[2])
            print("Current Address:", data[3])
            print("Current Blood Group:", data[4])
            print("Current DOB:", data[5])
            print()

            x = int(input("\nEnter the number of field that you want to update : "))
            print()

            if x<0:
                print(" ⚠️  Invalid input!\n")
            else:
                print("Please select the field you wish to update   (1-5).")
                print("1. Name")
                print("2. Father's Name")
                print("3. Address")
                print("4. Blood Group")
                print("5. Date of Birth\n")

                s = ""
    
                for i in range(1,x+1):
                    y = input(f"Enter field {i} :")
                    s+=y
    
                
                for i in s:
                    if i=='1':
                        name = input("Enter New Name : ")
                        cur.execute("""update driving_licence set   Name=%s where dl_no=%s""",(name, dlno))
                        con.commit()
                    if i=='2':
                        fnm = input("Enter New Father Name :")
                        cur.execute("""update driving_licence set   FName=%s where dl_no=%s""",(fnm, dlno))
                        con.commit()
                    if i =='3':
                        address = input("Enter New Address :")
                        cur.execute("""update driving_licence set   Address=%s where dl_no=%s""",(address, dlno))
                        con.commit()
                    if i=='4':
                        bg = input("Enter New Blood Group : ")
                        cur.execute("""update driving_licence set   BG=%s where dl_no=%s""",(bg, dlno))
                        con.commit()
                    if i=='5':
                        dob = input("Enter New Date of Birth    (YYYY-MM-DD)")
                        cur.execute("""update driving_licence set   DOB=%s where dl_no=%s""",(dob, dlno))
                        con.commit()
    
                print("\n✅ Record Updated Successfully!")

# RECORD DELETION
    elif n == 3:

        dlno = input("Enter Licence Number to be deleted: ")

        cur.execute(
            "SELECT * FROM driving_licence WHERE dl_no=%s",
            (dlno,)
        )
        data = cur.fetchone()

        if data is None:
            print("Licence Number does not exist!")

        else:
            print("\nLicence Holder:", data[1])
            confirm = input("Are you sure to delete? (Y/N): ")

            if confirm.upper() == 'Y':

                cur.execute(
                    "DELETE FROM driving_licence WHERE dl_no=%s",
                    (dlno,)
                )

                con.commit()

                print("✅ Record Deleted Successfully!")

            else:
                print("Deletion Cancelled!")


# RECORD DISPLAY

    elif n == 4:

        cur.execute("SELECT * FROM driving_licence")

        records = cur.fetchall()

        if len(records) == 0:
            print("No Records Found!")

        else:
            print("\n--- 📋 DRIVING LICENCE RECORDS ---")

            for data in records:
                print("--------------------------------")
                print("Licence Number:", data[0])
                print("Name:", data[1])
                print("Father's Name:", data[2])
                print("Address:", data[3])
                print("Blood Group:", data[4])
                print("Date of Birth:", data[5])
                print("Issue Date:", data[6])
                print("Valid Date:", data[7])

# EXIT AND CONNECTION CLOSURE

    elif n == 0:
        break

    else:
        print("Invalid Choice!")

    ch = input("\nDo you want to continue (Y/N): ")

    if ch.upper() != 'Y':
        break

print()
print("="*65)
print("|        🙏 THANK YOU FOR USING OUR DRIVING LICENCE SYSTEM!     |")
print("="*65)
print("="*65)
print("|               Have a Safe and Pleasant Journey! 🚘            |")
print("="*65)


cur.close()
con.close()
