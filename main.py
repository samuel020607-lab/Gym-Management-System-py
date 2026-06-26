from gym_system import GymSystem
from member import Member
from plan import Plan 
from payment import Payment 
'''We import all the necessary classes from each respective module '''

gym = GymSystem("My Gym",[],[],[])
gym.load_members_from_file("members.txt")


while True:
    print("\nMain Menu: Gym System") 
    print("------------------------------")
    print("1. Add new member")
    print("2. Show all members")
    print("3. All membership plan")
    print("4. Show all plans")
    print("5. Record payment")
    print("6. Show all payments")
    print("7. Update member information")
    print("8. Save members to a list")
    print("9. Exit")

    ch = input("Please enter your choice: ")

    if ch == '1':
        print("Add New Member")
        name = input("Enter member name: ")
        email = input("Enter member email: ")
        phone = input("Enter member phone: ")
        membership_status = input("Enter membership status (active/inactive): ")
        member_id = len(gym.members) + 1 # It generates a new member ID based on the current number of members in the gym.
        new_member = Member(member_id, name, email, phone, membership_status)
        gym.add_member(new_member)

    elif ch == '2':
        print("Show All Members")
        gym.show_members()

    elif ch == '3':

        plan_id = len(gym.plans) + 1
        plan_name = input("Enter plan name: ")
        duration = int(input("Enter plan duration (in months): "))
        price = float(input("Enter plan price: "))
        new_plan = Plan(plan_id, plan_name, duration, price)
        gym.add_plan(new_plan)
        print(f"Plan added: {new_plan}")

    
    elif ch == '4':
        print("Show All Plans")
        gym.show_plans()

    elif ch == "5":
        print("Record Payment")
        
        member_id = input("Enter member ID: ")
        payment_date = input("Enter payment date: ")
        payment_method = input("Enter payment method: ")

        try:
            amount = float(input("Enter Payment amount: "))

            if amount <= 0:
                print("Error: Payment amount must be greater than zero")
            else:
                payment_id = len(gym.payments) + 1
                payment = Payment(payment_id, member_id, amount, payment_date, payment_method)
                if gym.record_payment(payment):
                    print("Payment. recorded successfully.")
                else:
                    print("Error: member Id not found")
        except ValueError:
            print("Error please enter a valid number for the payment.")
    
    


    elif ch == "6":
        print("Show all Payments")
        gym.show_payments()

    elif ch == "7":
        print("Update Member Information")
        member_id = input("Enter member ID: ")
        new_name = input("Enter new name:")
        new_email = input("Enter new email:")
        new_phone = input("Enter new phone:")
        new_membership_status = input("Enter new membership status (active/inactive): ")
        if new_membership_status not in ["active","inactive"]:
            print("Error status must be Active or inactive")
        else:
            updated_member = gym.update_member(
                member_id,
                new_name if new_name else None, 
                new_email if new_email else None,
                new_phone if new_phone else None,
                new_membership_status if new_membership_status else None 
                )
            

        if updated_member:
            print(f"Member information updated: {updated_member}")
        else:
            print("Member not found.")

    elif ch == '8':
        gym.save_members_to_file("members.txt")
        print("Members saved to file successfully.")


    elif ch == '9':
        print("Exiting the program.")
        break 

    else:
        print("Invalid choice. Please try again.")
