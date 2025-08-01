# write a python function that returns todays date in the format mm/DD/YYYY and prints it to the console
from datetime import datetime

def print_todays_date():
    today = datetime.now()
    formatted_date = today.strftime("%m/%d/%Y")
    print(formatted_date) 

# Call the function to print today's date
print_todays_date()