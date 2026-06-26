class Member:
    """Represent a member of the Gym with attributes"""
    
    def __init__(self,member_id,name,email,phone,membership_status):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.phone = phone
        self.membership_status = membership_status


    def __str__(self):
        return f"Member(member_id={self.member_id}, name={self.name}, email={self.email}, phone={self.phone}, membership_status={self.membership_status})"
    
    
    def update_info(self,name=None,email=None,phone=None, new_membership_status=None):
     #Update the members information with new values.
       if name:
            self.name = name
       if email:
            self.email = email
       if phone:
            self.phone = phone
       if new_membership_status:
            self.membership_status = new_membership_status


    def get_info(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "membership_status": self.membership_status
        }
    
    def file_format(self):
        #Return the member data in a CSV format.
        return f"{self.member_id},{self.name},{self.email},{self.phone},{self.membership_status}\n"