from member import Member
from plan import Plan
from payment import Payment


class GymSystem:
    """The class represents the base of the gym management system."""
    def __init__(self, gym_name,members,plans,payments):
        self.gym_name = gym_name
        self.members = members
        self.plans = plans
        self.payments = payments

    def add_member(self,member):
        #Add a new member to the gym.
        self.members.append(member)

    def add_plan(self,plan):
        #Add a new plan to the Gym.
        self.plans.append(plan)

    def show_members(self):
        #Display all the current members in the gym.
        if not self.members:
            print("No members found.")
            return
        for member in self.members:
            print(member)

    def show_plans(self):
        #Display all the plans available in the gym.
        if not self.plans:
            print("No plans found.")
            return
        for plan in self.plans:
            print(plan)

    def record_payment(self,payment):
        #Record a payment if the member exists in the gym.
        member = self.find_member_by_id(payment.member_id)
        if member :
            self.payments.append(payment)
        else:
            print("Member not found.")

    def show_payments(self):
        #Display all the payments recorded in the gym.
        if not self.payments:
            print("No payments found.")
            return
        for payment in self.payments:
            print(payment)
    
    def update_member(self,member_id, name=None,email=None,phone=None,new_membership_status=None):
        #Update the information of a member if they exist in the gym.
        for member in self.members:
            if str(member.member_id) == str(member_id):
                member.update_info(name, email, phone, new_membership_status)
                return True
        return False

    def find_member_by_id(self,member_id):
        for member in self.members:
            if member.member_id == member_id:
                return member
        return None
    
    def save_members_to_file(self, filename):
        # this saves the members data to a file in CSV format.
        with open(filename, 'w') as file:
            for member in self.members:
                file.write(member.file_format() )

    def save_plans_to_file(self, filename):
        # this saves the plans data to a file in CSV format.
        with open(filename, 'w') as file:
            for plan in self.plans:
                file.write(plan.file_format() )
    
    def load_members_from_file(self,filename):
        #this load the members from a CSV file.
        try:
            with open(filename, 'r') as file:
                for line in file:
                    line= line.strip()

                    if not line:
                        continue

                    parts = line.split(",")

                    if len(parts) != 5:
                        print(f"Warning a invalid line was skipped: {line}")
                        continue

                    member_id, name,email,phone,membership_status = [part.strip()for part in parts] 
                    member= Member(member_id,name,email,phone,membership_status)
                    self.members.append(member)
        except FileNotFoundError:
            print("memebers file was not found.")
    