class Plan:
    """The class to represent the subscription plans for the Gym Management system."""
    
    def __init__(self,plan_id,plan_name,duration,price):
        self.plan_id = plan_id
        self.plan_name = plan_name
        self.duration = duration
        self.price = price 

    def __str__(self):
        return f"Plan(plan_id={self.plan_id}, plan_name={self.plan_name}, duration= {self.duration}, price={self.price})"
    
    def update_price(self,new_price):
        self.price = new_price
    
    def get_plan_details(self):
        return {
            "plan_id": self.plan_id,
            "plan_name": self.plan_name,
            "duration": self.duration,
            "price": self.price
        
        }
    def file_format(self):
        #Return the plan data in a CSV format.
        return f"{self.plan_id},{self.plan_name},{self.duration},{self.price}"
    
