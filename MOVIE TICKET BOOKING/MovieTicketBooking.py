print("Welcome to the Movie Theater Booking System!\nPrices: Row 1-3 = ₹500, Row 4-5 = ₹300\n ")
seats = [[0]*10 for i in range(5)]
prices = [500, 500, 500, 300, 300]
while True:
    choice = input('Please enter operation (Book/Check/Cancel/Total/Exit):').strip().upper().split()
    if choice[0] == 'BOOK':
        row, column = int(choice[1]) -1, int(choice[2]) -1
        if seats[row][column]:
            print('Seat is already booked.')
        else:
            seats[row][column] = 1
            print(f'Seat {row+1}-{column+1} booked successfully.')
    elif choice[0] == 'CHECK':
        row, column = int(choice[1]) -1, int(choice[2]) -1
        print("Booked" if seats[row][column] else "Available")
    elif choice[0] == 'CANCEL':
        row, column = int(choice[1]) -1, int(choice[2]) -1
        if seats[row][column]:
            seats[row][column] = 0
            print('Booking Cancelled.')
        else:
            print('Seat is not booked.')
    elif choice[0] == 'TOTAL':
        print("Total Revenue:", sum(prices[row] for row in range(5) for column in range(10) if seats[row][column]))
    elif choice[0] == 'EXIT':
        print('Thank you for using the system.')
        break
    else:
        print('Invalid operation. Please try again.')