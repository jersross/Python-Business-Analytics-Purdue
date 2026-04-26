#prompt
#Jered Ross
""" 1.	As part of the check-in, prompt the user to enter the car name (e.g., Red 1969 Triumph TR6), MSRP 
(manufacturer’s suggested retail price), cost, and code of the type of car (0 = domestic or 1 = import) for each car
2.	Once the check-in is complete, your program should then print out a summary of the shipment including:
a.	For each car … Car name, the MSRP, cost, potential gross profit for the car (you’ll need to calculate this), 
adjusted potential gross profit (you’ll need to calculate this … for domestic cars, there’s no expected adjustment, 
but for imports we expect to have to adjust the gross profit downward by 1.75% based on last year’s margins), and whether the car is domestic or import (the code should be converted to the word “domestic” or “import” accordingly).
b.	After printing out the individual information for each of the cars, you will them print out the totals for the shipment including:
i.	The total of the MSRPs for the five cars
ii.	The total cost for the five cars
iii.	The total potential gross profit of the five cars
iv.	The total adjusted potential gross profit of the five cars

Note: This may best be accomplished by accumulating the various totals as you do the check-in (in 1 above) or perhaps as you print out the individual info for the cars (in 2a above) 
 """
#The goal here will be ti establish a dictionary, use the car id, i, as the key and then have a
# nested dictionary as the value pair. This will look like {key : {}}

car_dict = {}
print('Please use the prompts below to enter information for the 5 cars below')
for i in range(5): 
    i+=1 
    car_name = input('Enter cars name: ')
    revenue = input('Enter the MSRP: ')
    cost = input('Enter the cost of the car: ')
    while True: 
        car_type = input('Is the car domestic or international? Enter 0 for domestic and 1 for international: ')
        if car_type == '0':
            car_type = 'domestic'
            break
        elif car_type == '1': 
            car_type = 'import'
            break
        else: 
            print('Invalid input. Please enter 1 or 0. ')
    car_dict[i] = {'name':car_name, 'revenue': revenue, 'cost':cost, 'car type': car_type}
#print(car_dict)
#setting variables for adding up totals
total_msrp = 0
total_cost = 0
total_potential_profit = 0 
total_adjusted_profit = 0

for key in car_dict: 
    #printing out individual car statements
    print(car_dict[key]['name'])
    potential_profit = int(car_dict[key]['revenue']) - int(car_dict[key]['cost'])
    if car_dict[key]['car type'] == 'import': 
        adjusted_profit = potential_profit * (1-.0175)
    else: 
        adjusted_profit = potential_profit
    print('Potential gross profit: ', potential_profit) 
    print('Adjusted gross potential profit: ', adjusted_profit)
    print('This car is a(n): ', car_dict[key]['car type'])
    #adding values to total variables and setting up remaining variables
    msrp = int(car_dict[key]['revenue']) 
    cost = int(car_dict[key]['cost'])
    #now we add! 
    total_msrp += msrp
    total_cost += cost
    total_potential_profit += potential_profit
    total_adjusted_profit += adjusted_profit

#Now we print out totals: 
print('The total MSRP is: $',total_msrp)
print('The total cost for the vehicles is: $', total_cost)
print('The total potential gross profit of the five cars is: $',total_potential_profit)
print('The total adjusted potential gross profit of the five cars is: $', total_adjusted_profit)
    
