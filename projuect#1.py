
import string


def add(a, b, c):
    return (a + b + c) / 3


while True:
    print("Student Average Trakinig")
    stu_name = input("Student name: ")
    print(f"{stu_name} input 'pysics', 'maths', 'history' sccore")
    try:
        pysics = float(input("Pysics sccore: "))
        maths = float(input("Maths sccore: "))
        history = float(input("History sccore: "))
    except ValueError:
        print("Type numberic value!!")
        continue

    if not all(0 <= score <= 100 for score in [pysics, maths, history]):
        print("Scores must be between 0 and 100")
        continue

    average = add(pysics, maths, history)
    print(f"Student name:{stu_name}")
    print(f"Phiscs sccore: {pysics}")
    print(f"Maths sccore: {maths}")
    print(f"History sccore: {history}")
    print(f"Average {average:.2f}")

    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"

    print(f"Grade '{grade}'")

    if average >= 50:
        print(f"{stu_name} is passed")
    else:
        print(f"{stu_name} is feald!")

    another = input("\nAdd another student? (yes/no): ").lower()
    if another != 'yes':
        break
