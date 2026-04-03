from datetime import datetime
month = int(input("Введи місяць: "))
day = int(input("Введи день: "))
now = datetime.now()
year = now.year
file = open("birthday_days.txt", "w")
for i in range(20):
    y = year + i
    try:
        date = datetime(y, month, day)
        weekday = date.strftime("%A")

        file.write(str(y) + " - " + weekday + "\n")
    except:
        file.write(str(y) + " - Невірна дата\n")

file.close()

print("Файл створено!")