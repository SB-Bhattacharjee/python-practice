def Print_First_10_Natural_Numbers():
    "Write a program to print the first 10 natural numbers using a while loop. Each number should be printed on a new line."
    n=10
    for i in range(1,n+1):
        print(i)
# Print_First_10_Natural_Numbers()
def Display_Negative_Numbers_10_to_1():
    "Write a program to display numbers from -10 to -1 using a for loop."
    for i in range(-10,0,1):
        print(i)
# Display_Negative_Numbers_10_to_1()
def Print_Done_After_a_Loop():
    "Write a program to display a message “Done” after the successful execution of a for loop that iterates from 0 to 4."
    for i in range(0,5):
        print(i)
    else:
        print("done")
# Print_Done_After_a_Loop()
def Sum_Numbers_from_1_to_N(number):
    " Write a program that accepts a number from the user and calculates the sum of all numbers from 1 up to that number."
    sum=0
    for i in range(number+1):
        sum+=i
        print(f"temp sum is {sum,i}")
    print(sum)
# Sum_Numbers_from_1_to_N(5)
def Print_a_Number_Multiplication_Table():
    "Create a program that takes an integer and prints its multiplication table from 1 to 10."
    number=int(input("number"))
    for i in range(1,number+1):
        print(number*i)
# Print_a_Number_Multiplication_Table()
def Calculate_Cubes_from_1_to_N():
    "Write a program that takes an integer n and prints the cube of every number from 1 to n in the format Current Number is : 1 and the cube is 1"
    number=int(input("enter number"))
    for i in range(1,number+1):
        print(f"the current number is {i} and its cube is {i**3}")
# Calculate_Cubes_from_1_to_N()
 