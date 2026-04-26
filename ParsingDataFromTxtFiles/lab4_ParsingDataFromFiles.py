#David Fulton Bryant, Jered Ross
#Lab 4

import os, openpyxl
from pathlib import Path
# Prompting the user to check in the five cars that are being delivered in this week’s shipment to include the car name, cost, MSRP, and car code which is either 0 (domestic) or 1 (international).
print("Input car name, cost, MSRP & car type (0 = domestic ; 1 = import for any additional cars you received this week") 
print("")

# Assigning the value yes so the subsequent while loop runs

#Global variables
newcar_data = {}
carid = 0
car_count = 0
line_count = 0
r = 1
#creating excel workbook: 
wb = openpyxl.Workbook()
sheet = wb.active
# renames sheet title to commissions 
sheet.title = "commissions"

# Initiating loop to enable user to input as many cars as they want
def car_add():
    car_name = input("car_name: ")
    cost = float(input("cost "))
    MSRP = float(input("MSRP "))
    car_type = int(input("type (0 = domestic ; 1 = import) "))
    commission = input("A = 35% ; B = 25% ; C = 15% ")
    global carid
    carid +=1
    global newcar_data
    newcar_data = {carid: {'name':car_name, 'MSRP': MSRP, 'cost': cost, 'car type': car_type, 'commission': commission}}
    update_file(newcar_data, carid)


def update_file(newcar,carid): 
    #update function
    #writing car data to file
    car_file_path = '/home/ross211/manifest.txt'
    car_contents = newcar[carid]
    car_name = str(car_contents['name'])
    car_cost = str(car_contents['cost'])
    car_MSRP = str(car_contents['MSRP'])
    car_type = str(car_contents['car type'])
    car_commission = str(car_contents['commission'])
    car_info = car_name + ' ' + car_MSRP + ' ' + car_cost + ' ' + car_type + ' ' + car_commission + '\n'
    with open(car_file_path, 'a') as file:
        file.write(car_info)
    print('car added to file successfully')

def read_contents():
    car_file_path = '/home/ross211/manifest.txt'
    with open(car_file_path, 'r') as file:
        for line in file:
            info = line.strip().split()
            print('Car name: ' + info[0] + '\n')
            print('MSRP: ' + info[1] + '\n')
            print('Cost: ' + info[2] + '\n')
            print('Car type: ' + info[3] + '\n')
            print('Commission (A = 35%, B = 25%, C = 15%): ' + info[4] + ' \n')
            global line_count
            line_count +=1 
            adj_grossprof_calc(line)
            
# car_count = 0

# will pass name, cost, msrp, code then calculate profit
def adj_grossprof_calc(line):
    car_info = line.split(' ')
    name = car_info[0]
    msrp = float(car_info[1])
    cost = float(car_info[2])
    code = car_info[3]
    commission = car_info[4]
    potential_commission = 0
    #unpack variables from read_contents: 
    # profit = msrp * cost
    # if import 
    # car_name = name
    global car_count
    # write function for creating excel

    profit = msrp - cost
        
    # adjust gross profit for imports
    if code == '1':
        adj_grossprof = profit * (1-.0175)
    else:
        adj_grossprof = profit
            
    # adjust commissions by commission code
    if commission == 'A':
        potential_commission = adj_grossprof * .35
    elif commission == 'B':
        potential_commission = adj_grossprof * .25
    else: 
        potential_commission = adj_grossprof * .15
    write_excel(name, potential_commission)
    

def write_excel(name, potential_commission):
    global r
    sheet.cell(row = r, column = 1).value = name
    sheet.cell(row = r, column = 2).value = potential_commission
    r = r + 1

while True:
    user_add = input("Type yes if you would like to add a vehicle to this week's pickup: ")
    if user_add.lower() == 'yes':
        new_car = car_add()
    else:
        read_contents()
        break
#saving workbook
#print('save working')
wb.save('/home/ross211/commissions.xlsx')