#A =  # Final Amount
p = 0   # Initial Principle
r = 0 # Interest Rate
t = 0 # number of time-periods elapsed

while True:
    p = float(input("Enter the principle amount: "))
    if p < 0:
        print("That principle amount is too low")
    else:
        break

while True:
    r = float(input("Enter the Interest-Rate: "))
    if r < 0:
        print("That Interest-Rate is unrealistic")
    else:
        break

while True:
    t = float(input("Enter the amount of Time it has to be paid-back (Years) : "))
    if t < 0:
        print("That amount of Time is too low")
    else:
        break

print(f"The Principle Amount is: ${p:,}")
print(f"The Interest-Rate is : {int(r)}%")
print(f"The Time period is within {int(t)} years")

total = p * pow((1 + r / 100), t)

print(f"The balance after {int(t)} years is ${total:,.2f}")