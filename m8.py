N = int(input("Введите N: "))
questions = 0
power = 1
while power < N:
    power =  power * 2
    questions = questions + 1
print("Минимальное количество вопросов:", questions)
