print("Please enter an amount in cents less than a dollar.")
cents = int(input())
q = int(cents / 25)
cents = cents % 25
d = int(cents / 10)
cents = cents % 10
n = int(cents / 5)
cents = cents % 5
p = int(cents)
print("Your change will be:")
print("Q:", q)
print("D:", d)
print("N:", n)
print("P:", p)