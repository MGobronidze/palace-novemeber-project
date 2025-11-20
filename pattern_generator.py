print(" Pattern Generator")

print("Choose a figure:")
print("1 - Triangle")
print("2 - Square")
print("3 - Pyramid")

choice = int(input("Enter your choice: "))

if choice == 1:
    for i in range(1, 6):
        for j in range(i):
            print("*", end="")
        print()

elif choice == 2:
    for i in range(5):
        for j in range(5):
            print("*", end="")
        print()

elif choice == 3:
    for i in range(1, 6):
        print(" " * (5 - i), end="")
        print("*" * (2 * i - 1))
else:
    print("Invalid choice!")
