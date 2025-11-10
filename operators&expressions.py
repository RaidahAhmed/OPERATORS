# 1. What is the difference between = and ==?
# = is an assignment operator that assigns a value to a given variable while == is a comparison operator used to compare two variables or expressions.
# 2. What is the output of 10 % 3?
# The output is 1. This is because the modulus function is used to determine the remainder after a number is divided by another.
# 3. Write an example using the not operator.
# not(10<20)
# The 'not' operator reverses a condition's true value. From above, since 10 is indeed less than 20 which is true, it'll print FALSE.
# 4. What will this print be?
# a = 4
# b = 2
# print(a ** b // b)
# The print will be 8. Using precedence, we first calculate the exponetiation a ** b. And 4**2 is 16. Then we calculate the floor which is 16//2 giving us 8.
# Area and Perimeter of a Rectangle.
# length = 8
# width = 3
# area = length * width
# perimeter = 2 * (length + width)
# print("Area:", area)
# print("Perimeter:", perimeter)
# When looking for the perimeter of a rectangle, we define the variables length and width since they are what is used to calculate the area and perimeter of a rectangle. The formula for calculating area is Length*Width and that for calculating perimeter is 2 * (Length+Width).
# 2. Check if a Number is Even
# num = int(input("Enter a number: "))
# print(num % 2 == 0)
#To check if a number is even, The input function asks the user to enter a number of their choice. But since the number is automaticlly taken as a string when using the input function, we add an 'int' function at the beginning to convert the text into an integer. The num % 2 is used to find the remainder of the number input by the user when divided by 2. When the remainder equalS 0 the result is True. When the remainder is not equal to 0 the result is False.
#3. Combine Logical Operators
#x = 7
#y = 10
#print(x > 5 and y < 15)
#The 'and' operator is a comparision operator. It prints TRUE when both expressions compared are true. And FALSE if they aren't. Value for variable x = 7. Value for variable y = 10. Since 7 > 5 and 10 < 15. Print TRUE.
#4. Temperature Check
#temp = 30
#print(temp > 25 and temp < 35)
#The 'and' operator is a comparision operator. It prints TRUE when both expressions compared are true. And FALSE if they aren't. Since the temp 30 > 25 and <35. Print TRUE.