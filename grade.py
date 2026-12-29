score = int (input("Enter your score (0-100): "))

if score == 100:
    print("Perfect Score!")
elif score >= 90:
    print("Grade: A")
elif score >= 75:
    print("Grade: B")
elif score >= 60:
    print("Grade: C")
else:
    print("Grade: Keep practicing")


n = int(input("Enter a number:"))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")

password = input("Enter the password: ")
if password == "opensesame":
    print("Access granted")
else:
    print("Access denied")
