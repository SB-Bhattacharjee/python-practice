from pynative_exercise_1 import input_dictionary as input_dictionary
from pynative_exercise_1 import input_list as input_list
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
def Filter_List_Numbers_by_Conditions():
    ''' Given a list of numbers, iterate through it and print numbers that satisfy these conditions:

The number must be divisible by five.
If the number is greater than 150, skip it and move to the next.
If the number is greater than 500, stop the loop entirely.'''
    L=[]
    input_list(L,3)
    for i in range(len(L)):
        if L[i]>500:
            break
        if L[i]>150:
            continue
        if L[i]%5==0:
            print(L[i])
# Filter_List_Numbers_by_Conditions()
def  Count_Occurrences_of_an_Element():
    " Given a list of numbers, use a loop to count how many times a specific number (e.g., 10) appears."
    L=[]
    input_list(L,4)
    element_to_count=int(input("which element to count"))
    counter=0
    for i in range(len(L)):
        if L[i]==element_to_count:
            counter+=1
    print(f"{element_to_count} appears {counter} times")
# Count_Occurrences_of_an_Element()
def Print_Elements_at_Odd_Indexes():
    "Given a Python list, use a loop to print only the elements that are located at odd index positions (index 1, 3, 5, etc.)."
    l=[]
    input_list(l,5)
    for i in range(1,len(l),2):
        print(l[i])
# Print_Elements_at_Odd_Indexes()
def Print_List_in_Reverse_Order():
    "Learn to loop backward with reversed(), so you can process the newest or last items first without copying or changing the list."
    l=[]
    input_list(l,4)
    for i in reversed(l): #read reversed() vs l.reverse() docs a bit pls
        print(i)
# Print_List_in_Reverse_Order()
def Reverse_a_String_No_Slicing():
    "Write a program that takes a string and reverses it using a for loop. While Pythons [::-1] shortcut is famous, reversing a string manually is a classic way to understand how sequences are constructed."
    string=input("enter your string")
    reverse_string=""
    for i in range(-1,-len(string),-1):
        reverse_string+=string[i]
    return reverse_string
# print(Reverse_a_String_No_Slicing()) 
def Count_Vowels_and_Consonants():
    "Write a program that counts the total number of vowels and consonants in a given sentence, ignoring spaces and special characters."
    string=input("enter string")
    vowels=0
    consonants=0
    for i in range(len(string)):
        if string[i].isalpha():
            if string[i].lower() in "aeiou":
                vowels+=1
            elif string[i].lower() not in "aeiou":
                consonants+=1
    print(f"no of vowels is {vowels},no consonants is {consonants}")
def Reverse_an_Integer(number):
    "Write a program to reverse a given integer number (e.g., 76542 should become 24567)."
    reversed=0
    count=0
    length=len(str(number))
    while number>0:
        digit=number%10
        number=number//10
        reversed+=10**(length-count-1)*digit
        count+=1
    return reversed
# Reverse_an_Integer( )
def Count_Digits_in_a_Number():
    "Write a program to count the total number of digits in a given integer using a while loop."
    number=int(input("number"))
    length=0
    while number>0:
        number//=10
        length+=1
    print(f"length of number is {length}")
# Count_Digits_in_a_Number()
def Find_Largest_and_Smallest_Digit():
    "Write a program to find the largest and smallest digit within a given integer (e.g., in 75869, the largest is 9 and the smallest is 5)."
    number=int(input("number"))
    maximum=0
    minimum=99
    while number>0:
        digit=number%10
        if digit>maximum:
            maximum=digit
        if digit<minimum:
            minimum=digit  
        number//=10
    print(f"maximum is {maximum},minimum is {minimum}")
# Find_Largest_and_Smallest_Digit()
def  Check_for_a_Palindrome_Number():
    "Write a program to check if a given number is a palindrome. A palindrome number is a number that remains the same when its digits are reversed (e.g., 121, 343)."
    number=int(input("number to check for pallindrome"))
    reversed_number=Reverse_an_Integer(number)
    if number==reversed_number:
        print(f"{number} is a pallindrome")
    else:
        print(f"{number} is not a pallindrome")
# Check_for_a_Palindrome_Number()
def Find_Factorial_of_a_Number():
    "Write a program to use a loop to find the factorial of a given number (e.g., 5!). The factorial of N is the product of all integers from 1 to N."
    number=int(input("number whose factorial is too be found"))
    factorial=1
    for i in range(1,number+1):
        factorial*=i
    print(f"facctorial of {number} is {factorial}")
# Find_Factorial_of_a_Number()
def Generate_a_Collatz_Sequence():
    "The Collatz conjecture states that if you start with any positive integer n, and if n is even, divide it by 2; if n is odd, multiply it by 3 and add 1. Repeat the process. The sequence will always eventually reach 1. Write a program to print this sequence for a given number."
    number=int(input("enter number"))
    while  number!=1:
        if number%2==0:
            number/=2
            print(number)
        elif number%2!=0:
            number=3*number+1
            print(number)
# Generate_a_Collatz_Sequence()
def Check_for_an_Armstrong_Number():
    " Write a program to check if a number is an Armstrong number. An Armstrong number (for a 3-digit number) is an integer such that the sum of the cubes of its digits is equal to the number itself (e.g., 153 = 1^3 + 5^3 + 3^3)."
    number=int(input("enter number to check if armgstrong number or not"))
    length=len(str(number))
    temp=0
    original=number
    for i in range(length):
        digit=number%10
        number//=10
        temp=temp+digit**length
    if temp==original:
        print(f"{temp} is an armstrong number")
    else:
        print(f"{temp} is not an armstrong number")
# Check_for_an_Armstrong_Number()
def Print_Right_Angled_Triangle_Number():
    "Write a program to print a right-angled triangle pattern where each row contains increasing numbers up to the row number."
    number=int(input("number of rows"))
    for i in range(1,number+1):
        for j in range(1,i+1):
            print(j,end=" ")
        print()
# Print_Right_Angled_Triangle_Number()
def Print_a_Decreasing_Number_Pattern():
    ''' Write a program to use for loop to print the following reverse number pattern:

5 4 3 2 1 
4 3 2 1 
3 2 1 
2 1 
1
'''
    number=5
    for i in range(5,0,-1):
        for j in range(i,0,-1):
            print(j,end=" ")
        print()
# Print_a_Decreasing_Number_Pattern()
def Print_Alternate_Numbers_1_20():
    " Write a program to print a pattern of alternate numbers from 1 to 20 (e.g., 1, 3, 5…)."
    number=20
    for i in range(1,20,2):
        print(i,end=" ")
# Print_Alternate_Numbers_1_20()
def Print_Alphabet_Pyramid_A_BB_CCC():
    "Write a program to print a triangle pattern where each row consists of the same letter, and the letter changes (increments) with each new row."
    number=int(input("number"))
    for i in range(0,number):
        for j in range(i+1):
            print(chr(65+i),end=" ")
        print()
# Print_Alphabet_Pyramid_A_BB_CCC()
def Print_a_Hollow_Square_Pattern():
    " Print a 5*5 square of stars where the middle is empty, leaving only the border"
    number=5
    for i in range(number+1):
        for j in range(number+1):
                if i==0 or i==number:
                    print("*",end="")
                elif j==0 or j==number:
                    print("*",end="")
                else:
                    print(" ",end="")
        print()
# Print_a_Hollow_Square_Pattern()
def Print_a_Star_Pyramid_Pattern():
    ''' Write a program to print the following pattern using nested loops:

* 
* * 
* * * 
* * * * 
* * * * * 
* * * * 
* * * 
* * 
*'''
    number=5
    for i in range(number):
        for j in range(i):
            print("*",end=" ")
        print()
    for i in range(number-1,0,-1):
        for j in range(i):
            print("*",end=" ")
        print()
Print_a_Star_Pyramid_Pattern()