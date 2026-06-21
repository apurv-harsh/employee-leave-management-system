import menu
from employee_manager import (emp_main_menu, menu_action, invalid_choice)


def main():
    while True:    
        print(f"\n============== EMPLOYEE LEAVE MANAGEMENT SYSTEM ===============\n")
        print("Select an option from the below:")
        emp_main_menu()

        try:
            user_choice = int(input("\nEnter your choice: "))
        except ValueError:
            print("\t*** Invalid choice, please enter a valid option from (1 - 12) ***\n")
            input("Press enter to continue to main menu...")
            continue
                    
        if user_choice == 12:
            print("\t*** Thank You!!! have a great day!!! ***\n")
            break            
        
        elif user_choice in menu.MENU_OPTIONS:
            print(f"\n===== {menu.MENU_OPTIONS[user_choice]} =====\n")
            menu_action(user_choice)

        else:
            invalid_choice()

        
if __name__ == "__main__":
    main()