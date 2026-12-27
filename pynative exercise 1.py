def input_list(L:List,n:int):
    "L is list,n is no elements"
    for i in range(n):
        a=int(input(f"element {i} "))
        L.append(a)
def input_dictionary(d:Dictionary,n:int):
    "d is dictionary,n is no elements"
    for i in range(n):
        key=input(f"key {i}")
        value=int(input(f"value {i}"))
        d[key]=value
def arethmetic_product_and_conditional_logic():
    "Write a Python function that accepts two integer numbers. If the product of the two numbers is less than or equal to 1000, return their product; otherwise, return their sum."
    int1=int(input("integer 1"))
    int2=int(input("inetegr 2"))
    if int1*int2<=1000:
        return int1*int2
    else:
        return int1+int2
#print(arethmetic_product_and_conditional_logic())
def Cumulative_Sum_of_a_Range():
    " Iterate through the first 10 numbers (0–9). In each iteration, print the current number, the previous number, and their sum."
    current_number=0
    previous_number=0
    for i in range(10):
        previous_number=current_number
        current_number=i
        print("current_number=",current_number,"previous_number=",previous_number)
        print("sum=",current_number+previous_number)  
#Cumulative_Sum_of_a_Range()
def String_Indexing_and_Even_Slicing():
    "Display only those characters which are present at an even index number in given string."
    n=input("string")
    print("printing even index letters")
    for i in range(len(n)):
        if i%2==0:
            print(n[i])
#String_Indexing_and_Even_Slicing()
def String_Slicing_and_Substring_Removal():
    "Write a function to remove characters from a string starting from index 0 up to n and return a new string."
    str=input("string")
    n=int(input("from 0 to what index"))
    sliced=str[n:]
    print(sliced)
#String_Slicing_and_Substring_Removal()
def Variable_Swapping_The_In_Place_Method():
    "Write a program to swap the values of two variables, a and b, without using a third temporary variable."
    a=int(input("first variable"))
    b=int(input("second variable"))
    print(f"before swapping {a} {b}" )
    a,b=b,a
    print(f"after swapping {a} {b}")
#Variable_Swapping_The_In_Place_Method()
def Calculating_Factorial_with_a_Loop():
    " Write a program that calculates the factorial of a given number (e.g., 5!) using a for loop."
    n=int(input("factorial"))
    c=1
    for i in range(1,n+1):
        c*=i
    print(f"factorial is {c}")
#Calculating_Factorial_with_a_Loop()
def  List_Manipulation_Add_and_Remove():
    "Create a list of 4 fruits. Add a new fruit to the end of the list, then remove the second fruit at index 1"
    L=["Nectarine","Italian plum","Nashi pear","Elderberry"]
    L.append(input("fruit"))
    L.pop(1)
    print(L)
#List_Manipulation_Add_and_Remove()
def String_Reversal():
   "Write a program that takes a string and reverses it (e.g., “Python” becomes “nohtyP”)"
   str=input("string")
   reversed_str=str[::-1]
   print(reversed_str)
#String_Reversal()
def Vowel_Frequency_Counter():
    " Write a program to count the total number of vowels (a, e, i, o, u) present in a given sentence."
    str=input("string")
    total=0
    for i in range(len(str)):
        if str[i].lower() in "aeiou":
            total+=1
    print(f"total no of vowels {total}")
#Vowel_Frequency_Counter()
def Finding_Extremes_Min_Max_in_a_List():
    L=[]
    n=int(input("no of elements"))
    input_list(L,n)
    minimum=min(L)
    Max=L[0]
    for i in range(n):
        if L[i]>Max:
            Max=L[i]
    print(f"max is {Max},min is {minimum}")
# Finding_Extremes_Min_Max_in_a_List()
def Removing_Duplicates_from_a_List(L:list,Cleaned_list:list):
    "Write a script that takes a list containing duplicate items and returns a new list with only unique elements"
    n=len(L)
    Cleaned_list=[]
    for i in range(n):
        if L[i] not in Cleaned_list:
            Cleaned_list.append(L[i])
    print(Cleaned_list)
#Removing_Duplicates_from_a_List()
def List_Comparison_and_Boolean_Logic():
    "Write a function to return True if the first and last number of a given list is the same. If the numbers are different, return False"
    L=[]
    n=int(input("no elements"))
    input_list(L,n)
    if L[0]==L[-1]:
        return True
    else:
        return False
# L=List_Comparison_and_Boolean_Logic()
# print(L)
def Filtering_Lists_with_Conditional_Logic():
    "Iterate through a given list of numbers and print only those numbers which are divisible by 5."
    L=[]
    n=int(input("no elements"))
    input_list(L,n)
    Divisible_by_5=[]
    for i in range(n):
        if L[i]%5==0:
            Divisible_by_5.append(L[i])
    return Divisible_by_5
# L=Filtering_Lists_with_Conditional_Logic()
# print(L)
def Substring_Frequency_Analysis():
    "Write a program to find how many times the substring “Emma” appears in a given string."
    str=input("enter string")
    finding=input("what word to count")
    ws=str.split()
    counter=0
    for i in ws:
        if i.lower()==finding.lower():
            counter+=1
    print(f"{finding} appeared {counter} times")
#Substring_Frequency_Analysis()
def Nested_Loops_for_Pattern_Generation():
    '''Print the following pattern where each row contains a number repeated a specific number of times based on its value.

1 
2 2 
3 3 3 
4 4 4 4 
5 5 5 5 5'''
    n=int(input("no of rows"))
    for i in range(1,n+1):
        for j in range(i):
            print(i,end=" ")
        print()
        '''# Pattern printing: use end=" " inside the inner loop to 
        stay on the same line, and a plain print() in the outer 
        loop (after the inner loop) to move to the next row.'''
#Nested_Loops_for_Pattern_Generation()
def Numerical_Palindrome_Check():
    "Write a program to check if a given number is a palindrome (reads the same forwards and backwards)."
    n=int(input("number"))
    b=n
    d=0
    a=len(str(n))
    for i in range(a):
        c=n%10
        print(c)
        n=n//10
        print(n)
        d+=10**(a-i-1)*c
        print(d)
    print(d)
    if d==b:
        print(f"{b} is pallindrome")
    else:
        print(f"{b} is not pallindrome")
#Numerical_Palindrome_Check()
def Merging_Lists_with_Parit_Filtering():
    "Create a new list from two given lists such that the new list contains odd numbers from the first list and even numbers from the second list."
    L1=[]
    L2=[]
    n1=int(input("no elements in L1"))
    n2=int(input("no elements in L2"))
    input_list(L1,n1)
    input_list(L2,n2)
    L3=[]
    for i in range(n1):
        if L1[i]%2!=0:
            L3.append(L1[i])
    for i in range(n2):
        if L2[i]%2==0:
            L3.append(L2[i])
    print(L3)
#Merging_Lists_with_Parit_Filtering()
def Integer_Digit_Extraction_and_Reversal():
    "Write a program to extract each digit from an integer in the reverse order."
    num=int(input("enter number"))
    rev=0
    temp=len(str(num))
    for i in range(temp):
        remainder=num%10
        num=num//10
        rev+=10**(temp-i-1)*remainder
    print(rev)
# Integer_Digit_Extraction_and_Reversal()
def Multi_Tiered_Income_Tax_Calculation():
    '''Calculate income tax for a given income based on these rules:
First $10,000: 0% tax
Next $10,000: 10% tax
Remaining income: 20% tax'''
    money=int(input("your money"))
    tax=0
    if money<10000:
        tax=0
    elif money<20000:
        tax=(money-10000)*10/100
    else:
        tax=(money-20000)*20/100+1000
    print(f"tax is {tax}")
# Multi_Tiered_Income_Tax_Calculation()
def Nested_Loops_for_Multiplication_Tables():
    "To master “Matrix Generation.” This builds on the nested loop concepts from Exercise 8 and applies them to generate a structured data table. This is essential for understanding how to populate 2D arrays or generate spreadsheets."
    num=10
    for i in range(1,11):
        for j in range(1,11):
            print(i*j,end="|")
        print()
# Nested_Loops_for_Multiplication_Tables()
def Downward_Half_Pyramid_Pattern():
    " Print a downward half-pyramid pattern using stars (*)."
    n=int(input("enter no rows"))
    for i in range(n):
        for j in range(n-i):
            print("*",end="")
        print()
# Downward_Half_Pyramid_Pattern()
def Custom_Exponentiation_Function(num,power):
    "Write a function called exponent(base, exp) that returns an integer value of the base raised to the power of the exponent."
    answer=1
    for i in range(power):
        answer*=num
    return answer
# print(Custom_Exponentiation_Function(5,2))
def Check_Palindrome_Number():
    " Write a program to check if a given number is a palindrome. A palindrome number remains the same when its digits are reversed (e.g., 121, 545)."
    num=int(input("enter no"))
    c=0
    copy=num
    length=len(str(num))
    a=0
    while num>0:
        d=num%10
        num=num//10
        c+=10**(length-a-1)*d
        print(c)
        a+=1
    if c==copy:
        return True
    else:
        return False
# print(Check_Palindrome_Number())
def Generate_Fibonacci_Series():
    "Write a program to print the first 15 terms of the Fibonacci series. The sequence starts with 0 and 1, and each subsequent number is the sum of the two preceding ones."
    n=int(input("no of numbers"))
    a=0
    b=1
    for i in range(n):
        print(a,end=" ")
        a,b=b,a+b
# Generate_Fibonacci_Series()
def Check_Leap_Year():
    ''' Write a program that takes a year as input and determines if it is a leap year.
A leap year is a year in the Gregorian calendar that contains an extra day, making it 366 days long instead of the usual 365. This extra day, February 29th, is added to keep the calendar synchronized with the Earth’s revolution around the Sun.
Rules for leap years: a year is a leap year if it’s divisible by 4, unless it’s also divisible by 100 but not by 400.'''
    year=int(input("year"))
    print(year,end=" ")
    if year%400==0:
        return True
    elif year%100==0:
        return False
    elif year%4==0:
        return True
    else:
        return False
# print(f"is your year and its {Check_Leap_Year()}ly a leap year")
def Merge_Two_Dictionaries():
    "Write a program that takes two separate dictionaries and merges them into one single dictionary."
    d1={}
    d2={}
    input_dictionary(d1,3)
    input_dictionary(d2,2)
    d3={}
    for k in d1:
        d3[k]=d1[k]
    for k in d2:
        d3[k]=d2[k]
    print(d1,d2,d3)
# Merge_Two_Dictionaries()    
def Find_Common_Elements():
    "Take two lists and find the elements that appear in both. Use Sets to perform the operation."
    L1=[]
    L2=[]
    L3=[]
    input_list(L1,2)
    input_list(L2,3)
    iterations=max(len(L1),len(L2))
    if iterations==len(L1):
        for i in range(iterations):
            if L1[i] in L2:
                L3.append(L1[i])
    else:
        for i in range(iterations):
            if L2[i] in L1:
                L3.append(L2[i])
    L4=[]
    Removing_Duplicates_from_a_List(L3,L4)   
    del L3,L2,L1
    print(L4) 
# Find_Common_Elements()
def Split_Odd_and_Even_Numbers():
    " Start with a list of 10 numbers. Iterate through them and sort them into two separate lists: one for even numbers and one for odd numbers."
    L=[]
    input_list(L,9)
    even=[]
    odd=[]
    for i in range(len(L)):
        if L[i]%2==0:
            even.append(L[i])
        else:
            odd.append(L[i])
    print(f"even:{even} odd:{odd}")
# Split_Odd_and_Even_Numbers()
def Print_Length_of_Each_Word():
    " Create a list of 5 words. Write a loop that iterates through the list and prints each word alongside its character count."
    L=["apple","banana","cherry","mango","lichi"]
    for i in range(len(L)):
        print(len(L[i]),L[i])
# Print_Length_of_Each_Word()
def Count_Word_Frequency(str:str):
    '''Write a program that counts how many times each word appears in a given paragraph and stores these counts in a dictionary.
    str is the string'''
    ws=str.split()
    d={}
    for w in ws:
        if w in d:
            d[w]+=1
        else:
            d[w]=1
    print(d)
# Count_Word_Frequency()
def Print_Alternate_Prime_Numbers():
    "Write a program to find all prime numbers up to 20, but only print every second (alternate) prime number found."
    n=20
    L=[]
    for i in range(2,n+1):
        factor=0
        counter=0
        for j in range(1,i+1):
            if i%j==0:
                factor+=1
        if factor==2:
            counter+=1
            L.append(i)
    for i in range(0,len(L),2):
        print(L[i])
# Print_Alternate_Prime_Numbers()
def Create_a_Dictionary_of_Squares():
    " Create a dictionary where the keys are numbers from 1 to 10 and the values are the squares of those numbers (e.g., 2: 4, 3: 9)."
    d={}
    for i in range(11):
        print(d)    
# Create_a_Dictionary_of_Squares()
def Replace_Spaces_with_Underscores():
    "Ask the user for a sentence. Replace every empty space in that sentence with an underscore (_) and print the final result."
    old_string=str(input("sentence"))
    new_string=old_string.replace(" ","_",-1)
    return new_string
# print(Replace_Spaces_with_Underscores())
def Print_Reverse_Number_Pattern():
    "Print a downward number pattern where each row starts with a decreasing value."
    for i in range(5,0,-1):
        for j in range(i,0,-1):
            print(j,end=" ")
        print()
# Print_Reverse_Number_Pattern()        
def Check_String_for_Digits():
    "Write a program to check if a user-entered string contains any numeric digits. Use a for loop to examine each character."
    string=input("enter string")
    counter=0
    for i in range(len(string)):
        if string[i].isdigit():
            counter+=1
    if counter!=0:
        print("string has digits in it is true")
    else:
        print("string has digits in it is false")
# Check_String_for_Digits()
def Capitalize_Each_Word_Without_title():
    "Write a program to capitalize the first letter of each word in a given string without using the built-in .title() method."
    string=input("enter string")
    L=list(string)
    L[0]=chr(ord(L[0])-32)
    for i in range(len(L)):
        if L[i]==" ":
            L[i+1]=chr(ord(L[i+1])-32)
    new_string="".join(L)
    print(new_string)
# Capitalize_Each_Word_Without_title()
def Simple_Countdown_Timer():
    "Create a countdown timer that starts from a given number and counts down to zero using a while loop."
    import time
    number=int(input("from what number"))
    while number>0:
        print(f"{number}")
        number-=1
        time.sleep(1)
# Simple_Countdown_Timer()
def Write_and_Read_a_File():
    "Write a program that creates a new text file named notes.txt, writes three separate lines of text to it, and then reads that file back to display the contents in the console."
    flobj=open("sample.txt","w")
    str=input("string")
    flobj.write(str)
    flobj.close()
    flobj=open("sample.txt","r")
    dt=flobj.read()
    print(dt)
Write_and_Read_a_File()
def Count_Words_in_a_File():
    "Write a script that opens an existing .txt file and counts the total number of words it contains."
    flobj=open("sample.txt","r")
    dt=flobj.read().split()
    flobj.close()
    total_words=len(dt)
    print(f"total no words is {total_words}")
Count_Words_in_a_File()

