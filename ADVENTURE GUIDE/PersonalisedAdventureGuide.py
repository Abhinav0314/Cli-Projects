#Part-1 Taking Input of user's name and Printing a welcoming massage

name = input("hello User!, Please enter your name :\n").strip().title()

msg = f'Hello {name}, Welcome to Personalised Adventure Club of 2A'

print(msg)

#Part-2 taking the input of destination and printing a message

destination = input("please enter your destination (mountain/beach):\n")

if destination.strip().lower() == "mountain":
    print("You selected Mountains")

elif destination.strip().lower() == "beach":
    print("You selected Beaches")

else:
    print("You selected unknown destination")

print("End")   

#part-3 taking the input of budget and printing a message based on budget

budget = int(input("Please enter your Budget:\n"))

if budget >= 500:
    print("You selected a luxury trip")

elif 200 >= budget < 500:    #in place of budget >= 200 and budget < 500
    print("You selected a good budget")

elif 200 < budget > 0:       #in place of budget < 200 and budget > 0
    print("You selected a budget trip")
    
else:
    print("Negative budget is not possible")

#part-4 taking the input of days and printing the cost of trip

days = int(input("enter days :\n"))

totalcost = budget * days

print("Your total cost is",totalcost)