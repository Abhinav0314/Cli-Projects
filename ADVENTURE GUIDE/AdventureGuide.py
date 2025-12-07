#Part-1 Taking Input of user's name and Printing a welcoming massage by function

def input_name():
    name = input("hello User!, Please enter your name :\n").strip().title()
    msg = f'Hello {name}, Welcome to Personalised Adventure Club of 2A'
    print(msg)

input_name()

#Part-2 taking the input of destination and printing a message by function

def input_destination():
    destination = input("please enter your destination (mountain/beach):\n").strip().lower()

    if destination.isalpha():
        if destination == "mountain":
            print("You selected Mountains")

        elif destination == "beach":
            print("You selected Beaches")
        else:
            print("You have entered unknown  destination")
            input_destination()
    
input_destination()

#part-3 taking the input of budget and printing a message based on budget by function and Error Handling

class budget_class:
    def input_budget(self):
        while True:
            try:
                self.budget = int(input("Please enter your Budget:\n"))
                
                if self.budget >= 500:
                    print("You selected a luxury trip")

                elif 200 >= self.budget < 500:    #in place of budgete >= 200 and budget < 500
                    print("You selected a good budget")

                elif 200 < self.budget > 0:       #in place of budget < 200 and budget > 0
                   print("You selected a budget trip")
    
                else:
                   print("Negative budget is not possible")
                break
            except ValueError:
                print("Invalid Budget")

my_budget = budget_class()     

my_budget.input_budget()

#part-4 taking the input of days and printing the cost of trip by function and Error Handling

Budget = my_budget.budget

def total_cost(Budget):
    while True:
        try:
            days = int(input("Please enter days :\n"))
            totalcost = Budget * days
            print("Your total cost is",totalcost)
            break
        except ValueError:
            print("You have entered invalid days")
            
total_cost(Budget)