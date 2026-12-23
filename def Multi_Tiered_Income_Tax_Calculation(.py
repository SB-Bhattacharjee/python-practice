def Multi_Tiered_Income_Tax_Calculation():
    '''Calculate income tax for a given income based on these rules:
First $10,000: 0% tax
Next $10,000: 10% tax
Remaining income: 20% tax'''
    money=int(input("your money"))
    tax=0
    for i in range(3):
        if i!=2:
            if money>10000:
                tax+=10000*(10*i/100)
            else:
                tax+=money*10/100
        else:
            tax+=(money-20000)*20/100
    print(tax)
Multi_Tiered_Income_Tax_Calculation()