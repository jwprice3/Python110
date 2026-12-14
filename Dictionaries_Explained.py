#The purpose of this is to display how ditionaries work

row1 = {"ID":1,"Name":"Bob Smith", "Email":"BSmith@Notmail.com"}
row2 = {"ID":2,"Name":"Sue Jones", "Email":"SueJ@Yayoo.com"}
table = [row1, row2]

'''
step 1 Print the message to indicate that the user is displaying items in the table. 
Use a for loop to iterate each element(row) in the list table. 
Inside the loop print each dictionary representing the row of data
'''

print(table)
for row in table:
    print(row)

'''
step 2 Show how to use the items() method of a dictionary(row1) to iterate through key-value pairs.
The for loop unpacks each pair in to myKey(the key) and myValue(the value) and then prints them.
'''

for myKey, myValue in row1.items():
    print(myKey, "=", myValue)

'''
Step 3. Show the values() stored in row1.
'''

print(row1.values())

'''
Step 4. Use keys() to show the keys stored in row1.
'''
print(row1.keys())