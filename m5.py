N = int(input("Введите максимальный объем кубика: "))
i = 1
while i ** 3 <= N:
    print (i ** 3, end=" ")
    i = i + 1
