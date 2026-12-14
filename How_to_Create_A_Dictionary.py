#Step 1
# Data
FILE_NAME = 'MyData_Dictionary_creation.txt'
file = None
row: dict = {}
table: list = []

#Step 2
# Create the table
row = {"ID": "1","Name":"Bob Smith", "Email":"BSmith@Notmail.com"}
table.append(row)

#Step 3
# Process the data
for Row in table:
    print(Row) #refers to the row mentioned in Step 2

#Step 4
# Get User Input
id = input("Enter an ID: ")
name = input("Enter an Name: ")
email = input("Enter an Email: ")
row = {"ID": id,"Name": name, "Email": email}

#Step 5
# Add it to the table
table.append(row)

#Step 6
# Display the contents of each row in the table
for each_row in table:
    print(each_row)
    print(each_row["ID"], each_row["Name"], each_row["Email"])

#Step 7
# Write the contents to a file for each row in the table
file = open(FILE_NAME, 'w')
for each_row in table:
    file.write(f'{each_row["ID"]},{each_row["Name"]},{each_row["Email"]}\n')
