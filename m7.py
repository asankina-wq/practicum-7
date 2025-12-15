n = int(input("Введите ответ Оли: "))
if n < 1:
    print("неверно")
else:
    temp = 1
    while temp < n:
        temp = temp * 2
    if temp == n:
        print("верно")
    else:
        print("неверно")
