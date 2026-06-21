
class LeaveRequest:
    leave_id_counter = 101
    def __init__(self,empid,fname,startdate,enddate,reason):
        self.leave_id = LeaveRequest.leave_id_counter
        self.emp_id = empid
        self.fname = fname
        self.start_date = startdate
        self.end_date = enddate
        self.reason = reason
        self.status = "PENDING"

        LeaveRequest.leave_id_counter += 1
    
    def __repr__(self):
        return (
            f"LeaveId: {self.leave_id} | "
            f"EmpId: {self.emp_id} | "
            f"Name: {self.fname} | "
            f"Start Date: {self.start_date} | "
            f"End Date: {self.end_date} | "
            f"Reason: {self.reason} |"
            f"Status: {self.status}\n"
        )