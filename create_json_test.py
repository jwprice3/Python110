try:
    file = open(FILE_NAME, "r")
    list_of_dictionary_data = json.load(file)
    for employee in employee_data:
        print(f"FirstName: {item['FirstName']}, LastName: {item['LastName']}, ReviewDate: {item['Course']}")
        file.close()
        except FileNotFoundError as e:
        print("JSON file must exist before running this script!\n")
        print("-- Technical Error Message -- ")
        print(e, e.__doc__, type(e), sep='\n')
        print("Prof. Justin will create a JSON for you..")
else:
    try:
        file = open(FILE_NAME, "r")
        employee_row1: dict = ["FirstName": "Cho", "LastName": "Chang", "ReviewDate": "1979-04-07", "ReviewRating": "4"]
        employee_data: list = [employee_row1]
        file = open("EmployeeRatings.json", "w")
        json.dump(employee_dictionary, file)
        file.close()
        except Exception as e:
        print("There was a non-specific error!\n")
        print("-- Technical Error Message -- ")
        print(e, e.__doc__, type(e), sep='\n')
        print("JSON document successfully created")