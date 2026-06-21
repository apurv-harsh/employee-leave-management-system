
import employee_manager
import leave_manager


MENU_OPTIONS = {
                 1: "Add Employee",
                 2: "View Employee",
                 3: "Edit Employee",
                 4: "Delete Employee",
                 5: "Apply Leave",
                 6: "View Leave",
                 7: "Edit Leave",
                 8: "Cancel Leave",
                 9: "Approve Leave",
                10: "Reject Leave",
                11: "Reports",
                12: "Exit"
            }

EDIT_OPTIONS = { 1: "Employee Department",
                 2: "Employee Salary", 
}

EDIT_OPTIONS_LEAVES = { 1: "Start Date",
                        2: "End Date", 
                    }

REPORT_OPTIONS = {
                "1": "All Employee Leave Report",
                "2": "Employee Leave Report",
            }

MENU_FUNC_CALL = {
                 1: employee_manager.add_employee,
                 2: employee_manager.view_employee,
                 3: employee_manager.edit_employee,
                 4: employee_manager.delete_employee,
                 5: leave_manager.apply_leave,
                 6: leave_manager.view_leave,
                 7: leave_manager.edit_leave,
                 8: leave_manager.cancel_leave,
                 9: leave_manager.approve_leave,
                 10: leave_manager.reject_leave,
                 11: leave_manager.reports_leave,
            }

