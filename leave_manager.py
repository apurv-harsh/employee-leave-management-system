
import sqlite3
from datetime import datetime
import menu 


def apply_leave():

    while True:
        try:
            empid_leave_str = input("Enter the employee id to apply leave: \n\tPress 'enter' to cancel the operation\n").strip()
            if empid_leave_str == "":
                print("\t*** Update operation cancelled by the user ***\n")
                print()
                input("Press Enter to return to the main menu...") 
                return
            empid_leave = int(empid_leave_str)         
            if empid_leave <= 0:
                print("\t*** Enter a valid employee id to apply leave ***\n")
                continue
        except ValueError:
            print("\t*** Enter a valid employee id ***\n")
            continue

        try:
            with sqlite3.connect("leave_management.db") as conn:
                cursor = conn.cursor()
                cursor.execute("PRAGMA foreign_keys = ON;")

                cursor.execute("""
                        SELECT fname, lname FROM employees where emp_id = ?""",
                        (empid_leave,))
                empdb = cursor.fetchone()

        except sqlite3.OperationalError as e:
            print(f"Database Error: {e}")
            return
                    
        if not empdb:
            print(f"\t*** Employee id {empid_leave} does not exist ***\n")
            continue
        break
    
    while True:
        try:
            start_date = datetime.strptime(input("Enter leave start date (YYYY-MM-DD): ").strip(),"%Y-%m-%d").date()
            break
        except ValueError:
            print("\t*** Enter date in valid format (YYYY-MM-DD) ***\n")
            continue
    while True:
        try:
            end_date = datetime.strptime(input("Enter leave end date (YYYY-MM-DD): ").strip(),"%Y-%m-%d").date()
            if end_date >= start_date:
                break
            else:
                print("\t*** End date should be greater than start date, enter a valid end date ***\n")
        except ValueError:
            print("\t*** Enter date in valid format (YYYY-MM-DD) ***\n")
            continue            

    while True:
        reason = input("Enter reason for the leave: ").strip()
        if reason.replace(" ","").isalpha():
            break
        else:
            print("\t*** Enter a valid reason for the leave ***\n")
            continue
    
    try:
        cursor.execute("""
                INSERT INTO leaves (emp_id, start_date, end_date, reason, status)
                VALUES(?, ?, ?, ?, ?)""",
                (empid_leave, str(start_date), str(end_date), reason, "Pending"),      
                )
        
        conn.commit()

    except sqlite3.OperationalError as e:
        print(f"Database Error: {e}")
             
    total_leaves = (end_date - start_date).days + 1
    print("Leaves applied successfully !!!")
    print(f"Total leaves applied for {total_leaves} day(s) between {start_date} and {end_date}")

    print()
    input("Press Enter to return to the main menu...")
    return
    

def view_leave():

    try:
        with sqlite3.connect("leave_management.db") as conn:
            cursor = conn.cursor()

            cursor.execute(""" 
                    SELECT l.leave_id, fname, lname, start_date, end_date, reason, status
                    FROM leaves l
                    INNER JOIN employees e on l.emp_id = e.emp_id"""
                    )
            leaves_all = cursor.fetchall()

    except sqlite3.OperationalError as e:
        print(f"\tDatabase Error: {e}")
    
        if not leaves_all:
            print("\t*** No leaves registered in the system ***\n")
            print()
            input("Press Enter to return to the main menu...")
            return
            
    print(f"\t{'ID':<4}| {'First Name':<12}| {'Last Name':<12}| {'Start date':<12}| {'End date':<12}| {'Reason':<20}| {'Status':<12}")
    print("\t" + "=" * 100)

    for leave in leaves_all:
        print(f"\t{leave[0]:<4}| {leave[1]:<12}| {leave[2]:<12}| {leave[3]:<12}| {leave[4]:<12}| {leave[5]:<20}| {leave[6]:<12}")

    print()
    input("Press Enter to return to the main menu...")
    return


def edit_leave():

    while True:
        try:
            edit_leave_id = input("Enter the leave id of the employee to be edited: \n\tPress 'enter' to cancel the operation\n").strip()
            if edit_leave_id == "":
                print("\t*** Update operation cancelled by the user ***\n")
                print()
                input("Press Enter to return to the main menu...") 
                return
            edit_leave = int(edit_leave_id)         
            if edit_leave <= 0:
                print("\t*** Enter a valid leave id to be edited ***\n")
                continue
            break
        except ValueError:
            print("\t*** Enter a valid leave id ***\n")
            continue

    try:
        with sqlite3.connect("leave_management.db") as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA foreign_keys = ON;")
                         
            cursor.execute("""
                        SELECT leave_id, start_date, end_date, reason, status  
                        FROM leaves
                        WHERE leave_id = ?""",
                        (edit_leave,)                           
            )
    except sqlite3.OperationalError as e:
        print(f"Database Error: {e}")
        return
    
    dbleaves = cursor.fetchone()
    
    if not dbleaves:
        print(f"\t*** Leave id {edit_leave} does not exist in leave register ***\n")
        print()
        input("Press Enter to return to the main menu...")
        return
    
    leave_id,start_date, end_date, reason, status = dbleaves

    if status != "Pending":
        print(f"\t*** Leave is in {status} status and cannot be modified ***\n")
        print()
        input("Press Enter to return to the main menu...")
        return
    
    print("\nWhat details would you like to update?")
    for key, value in menu.EDIT_OPTIONS_LEAVES.items():
        print(f"\t{key}. {value}")
    while True:
            try:
                edit_choice = int(input("Enter your choice (1 or 2): "))
                if edit_choice not in (1,2):
                    print("\t*** Enter a valid choice from options (1 or 2): ")
                    continue
                break
            except ValueError:
                print("\t*** Enter a valid choice from options (1 or 2): ")
                continue
    if edit_choice == 1:
        while True:
            try:
                new_start_date = datetime.strptime(input("Enter start date (YYYY-MM-DD): "),"%Y-%m-%d").date()
                if str(new_start_date) > str(end_date):
                    print("\t*** Start date cannot be greater than end date, enter a smaller start date ***\n")
                    print(f"End date of your leave is {end_date}")
                    continue
                break
            except ValueError:
                print("\t*** Enter a valid start date in the format (YYYY-MM-DD) ***\n")
                continue

        try:
            cursor.execute("""
                    UPDATE leaves SET start_date = ? WHERE leave_id = ?""",
                    (new_start_date,edit_leave_id),      
                        )
            conn.commit()

            cursor.execute("""
                    SELECT start_date FROM leaves 
                    WHERE leave_id = ?""",
                    (edit_leave_id,)       
                           )

            updated_date = cursor.fetchone()
    
        except sqlite3.OperationalError as e:
            print(f"Database Error: {e}")
            return
        
        if updated_date[0] == str(new_start_date): 
            print(f"\t*** Leave id {edit_leave_id} updated successfully with new start date {updated_date[0]} ***\n")
        else:
            print("Leave update failed")
    
    elif edit_choice == 2:
        while True:
            try:
                new_end_date = datetime.strptime(input("Enter start date (YYYY-MM-DD): "),"%Y-%m-%d").date()
                if start_date > new_end_date:
                    print("\t*** Start date is greater than end date, enter a smaller start date ***\n")
                    print(f"Start date of your leave is {start_date}")
                    continue
                break
            except ValueError:
                print("\t*** Enter a valid start date in the format (YYYY-MM-DD) ***\n")
                continue
        try:
            cursor.execute("""
                    UPDATE leaves SET end_date = ? WHERE leave_id = ?""",
                    (new_end_date,edit_leave_id), 
                           )
            
            conn.commit()

        except sqlite3.OperationalError as e:
            print(f"Database Error: {e}")
            return
    print()
    input("Press Enter to return to the main menu...")
    return


def cancel_leave():
        
    while True:
        try:
            cancel_leave_id = input("Enter the leave id of the employee to be cancelled: \n\tPress 'enter' to cancel the operation\n").strip()
            if cancel_leave_id == "":
                print(f"\t*** Cancel operation cancelled by the user ***\n")
                print()
                input("Press Enter to return to the main menu...") 
                return
            cancel_leave = int(cancel_leave_id)         
            if cancel_leave <= 0:
                print(f"\t*** Enter a valid leave id to be cancelled ***\n")
                continue
            break
        except ValueError:
            print(f"\t*** Enter a valid leave id ***\n")
            continue
    
    try:
        with sqlite3.Connection("leave_management.db") as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA foreign_keys = ON;")

            cursor.execute("""
                    SELECT l.leave_id, fname, lname, status
                    FROM leaves l
                    INNER JOIN employees e on l.emp_id = e.emp_id
                    WHERE leave_id = ? """,
                    (cancel_leave,),
            )
    except sqlite3.OperationalError as e:
        print(f"Database Error: {e}")
        print()
        input("Press Enter to return to the main menu...")
        return  
    
    cancelleaves = cursor.fetchone()

    if not cancelleaves:
        print(f"\t*** Leave id {cancel_leave} does not exist in leave register ***\n")
        print()
        input("Press Enter to return to the main menu...")
        return
    
    leave_id, fname, lname, status = cancelleaves
    
    if status not in ("Pending", "Approved"):
        print(f"\t*** Leave is in {status} status and cannot be cancelled ***\n")
        print()
        input("Press Enter to return to the main menu...")
        return
    
    cursor.execute("""
            UPDATE leaves SET status = ? WHERE leave_id = ?""",
            ("Cancelled", cancel_leave),        
                    )
    
    conn.commit()

    cursor.execute("""
            SELECT status FROM leaves WHERE leave_id = ?""",
            (cancel_leave,)       
                    )
    
    cancelstatus = cursor.fetchone()
    db_cancel_status, = cancelstatus

    if db_cancel_status == "Cancelled":
        print(f"\t*** Leave Id {leave_id} for {fname} {lname} got cancelled successfully !!!")
    else:
        print(f"\t*** Leave Id {leave_id} for {fname} {lname} could not be cancelled")
    
    print()
    input("Press Enter to return to the main menu...")  
    return


def approve_leave():

    while True:
        try:
            approve_leave_id = input("Enter the leave id of the employee to be approved: \n\tPress 'enter' to cancel the operation\n").strip()
            if approve_leave_id == "":
                print("\t*** Leave Approve operation cancelled by the user ***\n")
                print()
                input("Press Enter to return to the main menu...") 
                return
            approve_leave = int(approve_leave_id)         
            if approve_leave <= 0:
                print("\t*** Enter a valid leave id to be approved ***\n")
                continue
            # break
        except ValueError:
            print("\t*** Enter a valid leave id to be approved ***\n")
            continue
    
        try:
            with sqlite3.Connection("leave_management.db") as conn:
                cursor = conn.cursor()
                cursor.execute("PRAGMA foreign_keys = ON;")

                cursor.execute("""
                        SELECT l.leave_id, fname, lname, start_date, end_date,status
                        FROM leaves l
                        INNER JOIN employees e on l.emp_id = e.emp_id
                        WHERE leave_id = ? """,
                        (approve_leave,),
                )
        except sqlite3.OperationalError as e:
            print(f"Database Error: {e}")
            print()
            input("Press Enter to return to the main menu...")
            return
    
        approveleaves = cursor.fetchone()
        
        if not approveleaves:
            print(f"\t*** Leave id {approve_leave} does not exist in leave register ***\n")
            continue
        break
    
    leave_id, fname, lname, start_date, end_date, status = approveleaves
    
    if status != "Pending":
        print(f"\t*** Leave is in {status} status and cannot be approved ***\n")
        print()
        input("Press Enter to return to the main menu...")
        return
    
    cursor.execute("""
            UPDATE leaves SET status = ? WHERE leave_id = ?""",
            ("Approved", approve_leave),
            )

    conn.commit()

    cursor.execute("""
            SELECT status FROM leaves WHERE leave_id = ?""",
            (approve_leave,)      
            ) 
    dbstatus = cursor.fetchone()
    
    if dbstatus[0] == "Approved":
        print(f"\t*** Leave id {leave_id} for {fname} {lname} from {start_date} to {end_date} is approved successfully !!!")
    else:
        print(f"\t*** Leave id {leave_id} for {leave_id} {lname} for {start_date} to {end_date} could not be approved")

    print()
    input("Press enter to continue to the main menu...")
    return
    

def reject_leave():

    while True:
        try:
            reject_leave_id = input("Enter the leave id of the employee to be rejected: \n\tPress 'enter' to cancel the operation").strip()
            if reject_leave_id == "":
                print("\t*** Leave Rejection operation cancelled by the user ***\n")
                print()
                input("Press Enter to return to the main menu...") 
                return
            reject_leave = int(reject_leave_id)         
            if reject_leave <= 0:
                print("\t*** Enter a valid leave id to be rejected ***\n")
                continue
            break
        except ValueError:
            print("\t*** Enter a valid leave id ***\n")
            continue
    
    try:
        with sqlite3.Connection("leave_management.db") as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA foreign_keys = ON;")

            cursor.execute("""
                    SELECT l.leave_id, fname, lname, start_date, end_date,status
                    FROM leaves l
                    INNER JOIN employees e on l.emp_id = e.emp_id
                    WHERE leave_id = ? """,
                    (reject_leave,),
            )
    except sqlite3.OperationalError as e:
        print(f"Database Error: {e}")
        print()
        input("Press Enter to return to the main menu...")
        return 
    
    rejectleaves = cursor.fetchone()
     
    if not rejectleaves:
        print(f"\t*** Leave id {reject_leave} does not exist in leave register")
        print()
        input("Press Enter to return to the main menu...")
        return
    
    leave_id, fname, lname, start_date, end_date, status = rejectleaves
    
    if status not in ("Pending", "Approved"):
        print(f"\t*** Leave is in {status} status and cannot be rejected")
        print()
        input("Press Enter to return to the main menu...")
        return
    
    cursor.execute("""
            UPDATE leaves SET status = ? WHERE leave_id = ?""",
            ("Rejected", reject_leave),
            )

    conn.commit()

    cursor.execute("""
            SELECT status FROM leaves WHERE leave_id = ?""",
            (reject_leave,)      
            ) 
    dbstatus = cursor.fetchone()
    
    if dbstatus[0] == "Rejected":
        print(f"\t*** Leave id {leave_id} for {fname} {lname} from {start_date} to {end_date} is rejected successfully !!!")
    else:
        print(f"\t*** Leave id {leave_id} for {leave_id} {lname} for {start_date} to {end_date} could not be rejected")

    print()
    input("Press enter to continue to the main menu...")
    return 


def reports_leave():
    
    print("\t*** Report Options ***")
    for key, value in menu.REPORT_OPTIONS.items():
        print(f"\t{key}. {value}")
    
    while True:
        try:
            report_choice = int(input("Enter the report to generate: "))
            if report_choice not in (1,2):
                print("\t*** Enter a valid option (1 or 2) ***\n")
                continue
            break
        except ValueError:
            print("\t*** Enter a valid option (1 or 2) ***\n")
            continue
                    
    if report_choice == 1:
        print("\t*** All Employee Leaves Report ***\n")
        try:
            with sqlite3.connect("leave_management.db") as conn:
                cursor = conn.cursor()
                cursor.execute("PRAGMA foreign_keys = ON;")
                cursor.execute("""
                    SELECT l.leave_id, fname, lname, start_date, end_date, reason, status
                    FROM leaves l
                    INNER JOIN employees e on l.emp_id = e.emp_id"""
                )
                
                all_report = cursor.fetchall()
        
        except sqlite3.OperationalError as e:
            print(f"Database Error: {e}")
            print()
            input("Press Enter to return to the main menu...")
            return
                
        if not all_report:
            print("\t*** No employees registered in the system ***\n")
            print()
            input("Press Enter to return to the main menu...")
            return
       
        print("-" * 110)
        print(f"{"All Employees Leave Report":^{110}}")
        print("-" * 110)
    
        print(f"\t{'ID':<4}| {'First Name':<12}| {'Last Name':<12}| {'Start date':<12}| {'End date':<12}| {'Reason':<20}| {'Status':<12}")
        print("\t" + "=" * 100)

        for leave in all_report:
            print(f"\t{leave[0]:<4}| {leave[1]:<12}| {leave[2]:<12}| {leave[3]:<12}| {leave[4]:<12}| {leave[5]:<20}| {leave[6]:<12}")

        print()
        input("Press Enter to return to the main menu...")
        return 
    
    elif report_choice == 2:
        while True:
            try:
                emp_id_str = input("Enter the emp id to generate leave report: \n\tPress 'enter' to cancel the operation").strip()
                if emp_id_str == "":
                    print("\t*** Employee Report operation cancelled by the user ***\n")
                    print()
                    input("\nPress Enter to return to the main menu...") 
                    return
                emp_id = int(emp_id_str)         
                if emp_id <= 0:
                    print("\t*** Enter a valid employee id to generate report ***\n")
                    continue
                break
            except ValueError:
                print("\t*** Enter a valid leave id ***\n")
                continue

            except ValueError:
                print("\t*** Enter a valid employee id ***\n")

        try:
            with sqlite3.connect("leave_management.db") as conn:
                cursor = conn.cursor()
                cursor.execute(""" PRAGMA foreign_keys = ON;""")

                cursor.execute("""
                        SELECT l.leave_id, e.fname, e.lname, l.start_date, l.end_date, l.reason, l.status
                        FROM leaves l
                        INNER JOIN employees e on l.emp_id = e.emp_id
                        WHERE l.emp_id = ? """,
                        (emp_id,),
                )
                
        except sqlite3.OperationalError as e:
            print(f"Database Error: {e}")
            print()
            input("Press Enter to return to the main menu...")
            return 

        empleave_dbreport = cursor.fetchall()

        if not empleave_dbreport:
            print(f"\t*** No leaves found for employee id {emp_id} in the system")
            print()
            input("Press Enter to return to the main menu...")
            return
        
        print("-" * 110)
        print(f"{"Indivudual Employee Leave Report":^{110}}")
        print("-" * 110)
    
        print(f"\t{'ID':<4}| {'First Name':<12}| {'Last Name':<12}| {'Start date':<12}| {'End date':<12}| {'Reason':<20}| {'Status':<12}")
        print("\t" + "=" * 100)

        for leave in empleave_dbreport:
            print(f"\t{leave[0]:<4}| {leave[1]:<12}| {leave[2]:<12}| {leave[3]:<12}| {leave[4]:<12}| {leave[5]:<20}| {leave[6]:<12}")
        
        print()
        input("Press Enter to return to the main menu...")
        return
