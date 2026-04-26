# Krannert Specialty Motors 
import random, sys
print("Please enter the following information")

def get_inputs(): 
    gross_income = float(input('What is the your annual gross income? '))
    loan_length = int(input('How many years is the loan going to be repaid over? Specify years of repayment. '))

    #calculating months
    loan_length = loan_length * 12

    interest_rate = float(input("What is the interest rate for this loan? Enter Annual Rate! Ex: 7% "))
    #turning whole number into decimal 
    interest_rate = (interest_rate / 100) / 12

    credit_score = int(input('What is your credit score? '))
    percentage_of_income = percentage_income(credit_score)
    #print (percentage_of_income)
    monthly_spendable_income = monthly_amount(gross_income, percentage_of_income)
    #print(monthly_spendable_income)
    final_loan_amount = a_calculation(monthly_spendable_income, interest_rate, loan_length)
    print('Your final loan amount is: ' + str(final_loan_amount))
    print("The highest monthly payment you can afford is: " + str(monthly_spendable_income))
    any_others()

#using A formula calculation for total principal amount
def a_calculation(income, interest, length):
    P = income
    I = interest
    N = length
    part_one = P * (((1 + I)**N) -1)
    part_two = (I * ((1 + I)**N))
    part_three = part_one / part_two
    final_figure = round(part_three,2)
    return final_figure



#calculating monthly amount
def monthly_amount(income, percentage):
    monthly = round(((income * percentage) / 12), 2)
    return monthly

def percentage_income(credit):
    if credit > 720:
        return .30
    elif credit >= 640 and credit <= 720:
        return .20
    elif credit >= 590 and credit <= 639:
        return .17
    elif credit >= 530 and credit <= 589:
        return .15
    else:
        return .15
## asking about any others
def any_others():
    while True:
        ask_continue = input('Do you have any more pre-approvals to process?: (Y or N): ')
        if ask_continue == 'Y':
            #break_continue = True
            get_inputs()
        elif ask_continue == 'N':
            print('Goodbye!')
            #break_continue = False
            break
        else: 
            print('Please enter Y or N.')
get_inputs()

