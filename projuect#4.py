'''Project_4'''


def serch():
    with open("project_4.txt", 'r') as f:
        for line in f.readlines():
            print(line.rstrip())


def add():
    name = input("Name: ")
    phone_number = input("Phone Number: ")

    with open("project_4.txt", 'a') as f:
        f.write(name + "|" + phone_number + "\n")


while True:
    mode = input(
        "Do You want To add contant or to serch. \nif you want add type add or if you want serch type serch if you want to quit type 'Q': ").lower()
    if mode == 'add':
        add()
    elif mode == 'serch':
        serch()
    elif mode == 'q':
        break
    else:
        print("Invalid input!")
        continue
