age = int(input("Введите сколько вам полных лет"))
name = "Илья"
hobby = "-футбол"
lesson = input("Какой ваш любимый урок?")
NOS = int(input("Какой ваш номер школы?"))
print(f"Мой возраст {age}. Меня зовут {name}. Моё хобби - {hobby}")
while True:
    if age < 18:
        print ("Тебе нельзя")
