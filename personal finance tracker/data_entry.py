from datetime import datetime 
CATEGOERIES = {'I':'Income','E':'Expenses'} #dictionary to map category input to full form

date_format = FORMAT = '%d/%m/%Y'  # Define the expected date format

def get_date(prompt,allow_default=False):
    date_str=input(prompt) #get date input from user
    
    #if user input is not empty
    if allow_default and not date_str:
        return datetime.now().strftime(date_format) #return current date in DD/MM/YYYY format

    try:
        valid_date=datetime.strptime(date_str,date_format) #try to parse the date input
        return valid_date.strftime(date_format) #return the date in DD/MM/YYYY format
    except ValueError:
        print("Invalid date format. Please enter date in DD/MM/YYYY format.")
        return get_date(prompt,allow_default) #recursively call the function until valid date is 
        
def get_amount():
    try:
        amount=float(input('Enter amount: ')) #get amount input from user and convert to float
        if amount<=0:
            raise ValueError('Amount must be positive.') #raise error if amount is not positive
        return amount
    except ValueError as e:
        print(e)
        return get_amount() 
    
def get_category():
    category=input('Enter category (Income as "I" or Expenses as "E"):').upper().strip()
    if  category in CATEGOERIES:
        return CATEGOERIES[category]  # Return the full form of the category
    print("Invalid category. Please enter 'I' for Income or 'E' for Expenses.")
    return get_category()  

    

def get_description():
    description=input('Enter Description (optional): ').strip()
    return description if description else 'N/A'  # Return 'N/A' if description is empty

''''ABOUT THIS FILE
This file contains functions to get and validate user input for date, amount, category, and description.
 
 In get_date function, user is prompted to enter a date in DD/MM/YYYY format. 
 If the input is empty and allow_default is True, current date is returned. If the input is invalid, user is prompted again until a valid date is entered.
 
 In get_amount function, user is prompted to enter an amount. If the input is not a positive number, user is prompted again until a valid amount is entered.
 
 In get_category function, user is prompted to enter a category as 'I' for Income or 'E' for Expenses. 
 If the input is invalid, user is prompted again until a valid category is enter
 
 In get_description function, user is prompted to enter a description which is optional. 
 If the input is empty, 'N/A' is returned.'''