import annotationlib


def addNotes():
    print("Enter your note.")
    print("Type END when you are finished.")

    lines = []

    while True:
        line = input()

        if line == "END":
            break

        lines.append(line)

    with open("notes.txt", "a") as file:
        file.write("\n".join(lines) + "\n")


def viewNotes():
    with open("notes.txt", "r") as file:
        notes = file.read()
        if notes:
            print(notes)
        else:
            print("Notes are empty")


while True:
    print("\n1. Add note")
    print("2. View notes")
    print("3. Exit")
    try:
        choice = int(input("Enter your choice"))
    except ValueError as error:
        print(error)

    if choice == 1:
        addNotes()

    elif choice == 2:
        viewNotes()

    elif choice == 3:
        break
    else:
        print("invalid choice")
