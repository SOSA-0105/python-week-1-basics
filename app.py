print("this thing fially works")  #prints output
print("Your full name?    D")

# Variable = container for a value (string, interger, float, boolean)
#         A variable behaves as if it was the vlaue it contains 

name = input("what is your name?  ") #this ask for a string or word

print("Your Name is "+ name)
# the plus sign means i am addind a variable into the sentence
last_name = input('WHAT IS YOUR LAST NAME? ')
my_last_name = "your last name"
# a string varibale is surrinded by double quotation
# whichever one you use you must be consistant 
print("my first name is " + name + " my last name is " + last_name)

#number variables-- intergers, floats
#interger is whole number
#float is a decimal

prompt = input("What is you age")
age = 48
# print("my age is" + str(age) ) 
print(f'my age is {age}')
#type conversion is whwen we convert one type to another

#boolean types means true or false
sunnyOutside = True
classInSession = True
prompt1 = input("is class in session?")
prompt2 = input("is it sunny outside?")
print(f'class is in session {classInSession}')
print(f'sunny outside? {sunnyOutside}')

prompt = input("what is the price of bull ticket?")
bullsTickets= 300.00
print(f'the price of Bulls Tickets{bullsTickets}')