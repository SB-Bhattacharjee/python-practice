def input_list(L,n):
    for i in range(n):
        a=int(input("number "))
        L.append(a)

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
Finding_Extremes_Min_Max_in_a_List()
            