# ------------------------------------------------------------------------------------------ #
# Title: Assignment08
# Desc: This assignment is the Employee Rating
# Change Log: (Who, When, What)
#   JP,11JUN24,Created Script
# ------------------------------------------------------------------------------------------ #
import json
import data_classes
import processing_classes
import presentation_classes

# Define the Data Constants
FILE_NAME: str = "EmployeeRatings.json"
# Define the Data Constants and variables
MENU: str = '''
------------ Employee Ratings -----------
  Select from the following menu:  
    1. Enter new employee rating data.
    2. Show current employee rating data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''



# --------SEPARATION OF CONCERNS-------------
#   OBJECT LAYER
#       Class: Person
#       Class: Employee
#
#   DATA LAYER
#       Class: FileProcessor
#
#   PRESENTATION LAYER
#       Class: IO
#
#   PROCESSING LAYER
#       Create/Read JSON file
#       Execute functions
#       Terminate program
# -------------------------------------------

#---------Object LAYER-----------------------
#define variables
employees: list = []  # a table of se
menu_choice: str = '' # Hold the choice made by the user.


# Processing --------------------------------------- #

#try:
    #read_employee_data_from_file(fileName=FILE_NAME, student_data=employees, employee_type=Employee):
    
#else:
    #FileProcessor.creation_of_json(fileName=FILE_NAME, student_data=employees)


# Beginning the main body of the script
while True:
    IO.output_menu(menu=MENU)

    # Present the menu of choices
    menu_choice=IO.input_menu_choice()
    # Present the menu of choices

    # Input user data
    if menu_choice == "1":  # This will not work if it is an integer!
        IO.input_student_data(student_data=students)
        continue

    # Present the current data
    elif menu_choice == "2":
        IO.output_student_courses(student_data=students)
        # Process the data to create and display a custom message
        continue

    # Save the data to a file
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(fileName=FILE_NAME, student_data=students)
        IO.output_student_courses(student_data=students)
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop

print("Program Ended")