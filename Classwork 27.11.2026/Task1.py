txt = int(input("Введите текст:"))
with open("weather_archive.txt ","r") as f:
    for line in f:
        print(line,end="")