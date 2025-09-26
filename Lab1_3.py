while True:
    try:
        n_str = input("Введіть ціле число N (від 2 до 8): ")
        N = int(n_str)
        if 2 <= N <= 8:
            break
        else:
            print("Помилка: число N повинно бути в діапазоні від 2 до 8.")
    except ValueError:
        print("Помилка: будь ласка, введіть коректне ціле число.")

print("-" * 20)

for i in range(1, N + 1):
    row_numbers = []
    for j in range(N, N - i, -1):
        row_numbers.append(str(j))
    
    output_string = " ".join(row_numbers)
    total_width = N * 2 - 1
    
    print(f"{output_string:>{total_width}}")