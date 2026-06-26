class Payment:
    """The class Payment represent payments for the Gym Management system."""
    
    def __init__(self,payment_id,member_id,amount,payment_date,payment_method):
        self.payment_id = payment_id
        self.member_id = member_id
        self.amount = amount
        self.payment_date = payment_date
        self.payment_method = payment_method

    def __str__(self):
        return f"Payment(payment_id={self.payment_id}, member_id={self.member_id}, amount={self.amount}, payment_date={self.payment_date}, payment_method={self.payment_method})"
    
    def update_payment(self,new_amount):
        self.amount = new_amount 

    def get_payment_info(self):
        return {
            "payment_id": self.payment_id,
            "member_id": self.member_id,
            "amount": self.amount,
            "payment_date": self.payment_date,
            "payment_method": self.payment_method
        }
    
    
    def file_format(self):
        #Return the payment data in a CSV format.
        return f"{self.payment_id},{self.member_id},{self.amount},{self.payment_date},{self.payment_method}"