numbers = [1, 3, 5, 9, 17]

print(f"{'Число':<8}{'Квадрат':<10}{'Куб'}")

for num in numbers:
    square = num ** 2
    cube = num ** 3
    print(f"{num:<8}{square:<10}{cube}")