n = int(input("Enter n: "))

temp = n
num_digits = len(str(n))
total = 0
digits = []

while temp > 0:
    digit = temp % 10
    total += digit ** num_digits
    digits.append(digit)
    temp //= 10

if n == total:
    digits.reverse()
    # Format the explanation text similar to the sample output
    explanation = " + ".join([f"{d}³" for d in digits]) if num_digits == 3 else " + ".join([f"{d}^{num_digits}" for d in digits])
    print(f"Armstrong Number ({explanation} = {n})")
else:
    print("Not an Armstrong Number")
