
import sqlite3
import menu


def emp_main_menu():
    for key, value in menu.MENU_OPTIONS.items():
        print(f"\t{key}. {value}")

def menu_action(user_choice):
    func_call = menu.MENU_FUNC_CALL.get(user_choice)
    if func_call:
        func_call()

def add_employee():
    while True:
        fname = input("\tEnter employee first name: ").strip()
        if fname.isalpha():
            break
        print("\t\t*** Please enter a valid first name ***\n")
    
    while True:
        lname = input("\tEnter employee last name: ").strip()
        if lname.isalpha():
            break
        print("\t\t*** Please enter a valid last name ***\n")

    while True:
        dept = input("\tEnter employee department name: ").strip()
        if dept.isalpha():
            break
        print("\t\t*** Please enter a valid department name ***\n")
        
    while True:
        sal_input = input("\tEnter employee salary: ").strip()
        if sal_input.isnumeric():
            sal = int(sal_input)
            break
        print("\t\t*** Enter salary as positive numeric value ***\n")

    try:
        with sqlite3.connect("leave_management.db") as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA foreign_keys = ON;")

            cursor.execute("""
                    INSERT INTO employees(fname,lname,dept,salary)
                    VALUES (?, ?, ?, ?)""",
                    (fname, lname, dept, sal))

            new_employee_id = cursor.lastrowid
            print(f"\n\tEmployee {fname} {lname} added successfully with ID: '{new_employee_id}' !!!")

    except sqlite3.OperationalError:
        print("\n\tDatabase Error: Could not write to the database. Ensure that the tables are initialized.")
    
    print()
    input("Press Enter to return to the main menu...")
    return

def view_employee():

    try:
        with sqlite3.connect("leave_management.db") as conn:
            cursor = conn.cursor()
            
            cursor.execute("SELECT emp_id, fname, lname, dept, salary FROM employees")
            rows = cursor.fetchall()

        if not rows:
            print("\t*** No employees registered in the system yet.***\n")
            return

        print(f"\t{'ID':<4} | {'First Name':<12} | {'Last Name':<12} | {'Dept':<15} | {'Salary':<10}")
        print("\t" + "=" * 60)

        # for emp_id, fname, lname, dept, salary in rows:
        for row in rows:
            print(f"\t{row[0]:<4} | {row[1]:<12} | {row[2]:<12} | {row[3]:<15} | {row[4]:<10}")
            
    except sqlite3.OperationalError as e:
        print(f"\t[Database Error]: {e}")
    
    print()
    input("Press Enter to return to the main menu...")
    return


def edit_employee():

    while True:
        try:
            edit_emp = input("Enter the employee id of the employee to be edited: \n\tPress 'enter' to cancel the operation\n").strip()
            if edit_emp == "":
                print("\t*** Update operation cancelled by the user ***")
                print()
                input("Press Enter to return to the main menu...") 
                return
            edit_emp = int(edit_emp)         
            if edit_emp <= 0:
                print("\t*** Enter a valid employee id to be edited ***\n")
                continue
            break
        except ValueError:
            print("\t*** Enter a valid employee id ***\n")
            continue

    try:
        with sqlite3.connect("leave_management.db") as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA foreign_keys = ON;")

            cursor.execute("""
                    SELECT fname, lname FROM employees where emp_id = ?""",
                    (edit_emp,))
            empdb = cursor.fetchone()
    except sqlite3.OperationalError as e:
        print(f"Database Error: {e}") 
        return

    if empdb is None:
        print(f"\t*** Employee id {edit_emp} does not exist ***\n")
        print()
        input("Press Enter to return to the main menu...")
        return
    
    print("\tWhat details would you like to update?")
    for key, value in menu.EDIT_OPTIONS.items():
        print(f"\t{key}. {value}")
    
    while True:
        edit_choice = int(input("Enter your choice (1 or 2): "))

        if edit_choice in (1, 2):
            break
        else:
            print("\t*** Enter a valid option (1 or 2) ***\n")

    if edit_choice == 1:
        while True:
            new_value = input("Enter new department name: ").strip()

            if new_value.replace(" ","").isalpha():

                try:
                    cursor.execute("""
                        UPDATE employees SET dept = ? WHERE emp_id = ?""",
                        (new_value, edit_emp))
                    conn.commit()
                except sqlite3.OperationalError as e:
                    print(f"Database Error: {e}")

                print(f"{menu.EDIT_OPTIONS[edit_choice]} for {empdb[0]} {empdb[1]} updated successfully")
                break
            print("\t*** Enter a valid department name ***")
    
    elif edit_choice == 2:
        while True:
            try:
                new_value = int(input("Enter the new salary to be updated: "))

                if new_value < 1:
                    print("\t*** Salary must be greater than 0 ***\n")
                    continue
                try:
                    cursor.execute("""
                        UPDATE employees SET salary = ? WHERE emp_id = ?""",
                        (new_value, edit_emp))
                    conn.commit()
                except sqlite3.OperationalError as e:
                    print(f"Database Error: {e}")

                print(f"{menu.EDIT_OPTIONS[edit_choice]} for {empdb[0]} {empdb[1]} updated successfully")
                break
            
            except ValueError:
                print("\t*** Salary must be greater numeric and than 0 ***\n")
                continue
    print()
    input("Press Enter to return to the main menu...")
    return


def delete_employee():
    while True:
        try:
            delete_emp_str = input("Enter the employee id of the employee to be deleted: \n\tPress 'enter' to cancel the operation\n").strip()
            if delete_emp == "":
                print("\t*** Delete operation cancelled by the user ***")
                print()
                input("Press Enter to return to the main menu...") 
                return
            delete_emp = int(delete_emp_str)         
            if delete_emp <= 0:
                print("\t*** Enter a valid employee id to be deleted ***\n")
                continue
            break
        except ValueError:
            print("\t*** Enter a valid employee id ***\n")
            continue
    try:
        with sqlite3.connect("leave_management.db") as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA foreign_keys = ON;")

            cursor.execute("""
                    SELECT fname, lname FROM employees where emp_id = ?""",
                    (delete_emp,))
            empdb = cursor.fetchone()
    
        if empdb is None:
            print(f"\t*** Employee id {delete_emp} does not exist ***\n")
            print()
            input("Press Enter to return to the main menu...")
            return
        print(f"\tEmployee Detail: {empdb[0]} {empdb[1]}\n")
        confirm = input("Press enter to confirm deletion")
        if confirm == "":
            cursor.execute("""
                    DELETE FROM employees WHERE emp_id = ?""",
                    (delete_emp,))
            conn.commit()
        print(f"\nEmployee id {delete_emp} | {empdb[0]} {empdb[1]} deleted successfully !!!")
    except sqlite3.OperationalError as e:
        print(f"\t[Database Error]: {e}")

    print()
    input("Press Enter to return to the main menu...")
    return

def invalid_choice():
    print("\n*** Invalid choice, please enter a valid option from (1 - 12) ***")
    print()
    input("Press Enter to return to the main menu...")
    return
