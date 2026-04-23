#Lab 3
# The goal is: 
#You will write program that allows a manager to query car data to provide information about:
#•	A specific car and a specific action/activity
#•	Aggregate information about an action/activity across all cars 
#   (e.g., the total number of oil changes across all cars or the total number of major mechanical issues across all cars)
# oil changes, bodywork incidents, mechanical issues, unique items tied to car
# number of enhancements. agentID

#dictionary
car_inventory = {'spider': {'agent id':0, 'oil changes': 15, 'bodywork incidents': 1},
'triangle': {'agent id': 0, 'oil changes': 4, 'mechanical issues': 0},
'shamrock': {'agent id':1, 'oil changes': 5, 'unique items': 3}, 
'marty': {'agent id': 2, 'oil changes': 3, 'enhancements': 6}
}


# created function to return aggregate function count
def aggregate_function(agg_function):
    total_count = 0
    for info in car_inventory.values(): 
        count_funct = int(info.get(agg_function,0))
        total_count += count_funct
    return total_count
#created a function to return car, action and agent id
def car_action(passed_car, action): 
    for car, item in car_inventory.items():
        if car == passed_car:
            chosen_action = item.get(action,0)
            chosen_car = car
            agent = item['agent id']
            return chosen_car, chosen_action, agent
        else:
            return 'car not found'

# trying to do while loop to loop user back through program if they wish
    #listing car information for each car so user can choose
print("Car information listed below")
for car, item in car_inventory.items():
    for subitem in item:
        print(car + ' has these actions: ' + subitem + ':' + str(item[subitem]))
    print('\n')

#asking for aggregate function choice 
print("what action do you wish to get aggregate information about?")
user_agg = input()
print(user_agg + '---> '+ str(aggregate_function(user_agg)))
user_car = input('Enter a car that you want more information on: ')
user_function = input('Enter an action that you wish to get a count for on this car: ')
result = (car_action(user_car,user_function))
agent_list = ['Mary Baker', 'Tokyo Drift', 'Elizabeth Fulton']
if result == 'car not found': 
    print ('car not found')
else:
    car, count, agent_id = result
    agent_name = agent_list[agent_id]
    print(car + ' had ' + str(count) + ' ' + user_function + ' and the agent is ' + agent_name)
#printing values and handling for car not found issue

#print statement for returned values
if user_function == 'oil changes' and int(count) >= 5:
    print('Warning: You should probably have the mechanic check this engine')
while True:
    print('would you like to choose a different aggregate function? (Y or N)')
    continue_agg = input()
    if continue_agg == 'Y':
        print("what action do you wish to get aggregate information about?")
        user_agg = input()
        print(user_agg + '---> '+ str(aggregate_function(user_agg)))
    elif continue_agg == 'N': 
        print('would you like to find information on a different car and action? (Y or N)')
        user_car_action = input() 
        if user_car_action == 'Y':
            user_car = input('Enter a car that you want more information on: ')
            user_function = input('Enter an action that you wish to get a count for on this car: ')
            temp_list = list((car_action(user_car,user_function)))
            #print(temp_list)

            agent_list = ['Mary Baker', 'Tokyo Drift', 'Elizabeth Fulton']
            if result == 'car not found': 
                print ('car not found')
            else:
                car, count, agent_id = result
                agent_name = agent_list[agent_id]
                print(car + ' had ' + str(count) + ' ' + user_function + ' and the agent is ' + agent_name)
        else:
            break
    







    

    

