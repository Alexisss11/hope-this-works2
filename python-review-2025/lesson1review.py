#Part one: For each line of code below, write what type of variable is being stored (string, integer, or float). Write your answer as a comment next to each line of code.

first_name = "Bro" # for example: this is a string
food = "pizza" # this is a string
email = "Bro123@fake.com" # this is a string
age = 25 # this is a int
quantity = 3 # this is a int
price = 10.99 # this is a float
gpa = 3.2 # this is a float
distance = 5.5 # this is a float

#Part 2 – Predict the Output

#Without running the code, predict what each line will print:
print(f"Hello {first_name}") # for example: Hello Bro
print(f"You like {food}") # for example: You like pizza
print(f"Your email is: {email}") # Your email is bro123@fake.com
print(f"You are {age} years old") # You are 25 years old
print(f"You are buying {quantity} items") # You are buying 3 items
print(f"The price is ${price}") # The price is $10.99
print(f"Your GPA is {gpa}") #Your GPA is 3.2
print(f"You ran {distance} km") # You ran 5.5 km


# Part 3 – Fix the Errors

# The following code has two mistakes.
# Find and fix them so it runs correctly.

name = Bro # "bro"
food = pizza # "pizza"
print(f"Hello {name}")
print(f"You like {food}") # add the quatation

# Missing quotes and wrong variable name
food = pizza #"pizza"
print(f"You like {favorite_food}") #print(f"You like {food})

# Wrong f-string format
age = 17
print("You are {age} years old") # print(f "You are {age} years old")

# Mismatched parentheses
price = 12.99
print(f"The total price is ${price}" #print(f"The total price is ${price})"
      

# Variable name spelled incorrectly
name = "Bro"
print("Hello " + {name}) 

# Using + instead of commas
name = "Bro"
print("Hello " + {name})

# Mixing single and double quotes incorrectly
email = "Bro123@fake.com'
print(f"Your email is: {email}")

# Forgot to include the f before the string
age = 21
print("You are {age} years old") # print(f "You are {age} years old")

# Trying to use a number as a variable
2cool = "yes"
print(f"Am I cool? {2cool}") #cant have number in the beginning 
#cannot start with a number, but it can end with one, cannot have any spaces 
# cannot use special characters, 
# 1st place = "winner" # incorrect
# first place = "winner" #inoccrect

# Missing curly braces
quantity = 3
print(f"You are buying quantity items") # print(f "You are buying {quanity} items")

# Using a reserved keyword
class = "ECS" #use str subject = "ECS"
print(f"You are in {class}") #print(f"You are in {subject}")



# Part 4 – Create Your Own

# Write a short Python program that:

# Creates at least three variables (a string, an integer, and a float)

# Prints a formatted message using f-strings that combines all three.
#  Example:
movie = "Inception"
rating = 9.5
year = 2010
print(f"My favorite movie is {movie}, released in {year}, rated {rating}/10!")
