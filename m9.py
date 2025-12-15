N, K, R = map(int, input("Введите N K R через пробел: ").split())
day = 1
length = N
while length < R:
    length = length * (1 + K / 100)
    day =  day + 1
print(day)
