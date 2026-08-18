# Farm Management System 

animals = []
animal_types = ("Cow", "Buffalo", "Calf")

def add_animal():
    print("\n===== ADD ANIMAL =====")

    name = input("Enter animal name: ")
    animal_type = input("Enter animal type (Cow/Buffalo/Calf): ")
    age = int(input("Enter animal age: "))

    if animal_type not in animal_types:
        print("Invalid animal type!")
        return

    animal = [name, animal_type, age]
    animals.append(animal)

    print("Animal added successfully!")


def view_animals():
    print("\n===== ALL ANIMALS =====")

    if len(animals) == 0:
        print("No animals added yet.")
        return

    for i in range(len(animals)):
        print(f"{i + 1}. Name: {animals[i][0]}")
        print(f"   Type: {animals[i][1]}")
        print(f"   Age: {animals[i][2]}")
        print()


def main():
    while True:
        print("""
===== FARM MANAGEMENT SYSTEM =====

1. Add Animal
2. View Animals
3. Exit
""")

        choice = input("Enter your choice: ")

        if choice =="1":
            add_animal()

        elif choice =="2":
            view_animals()

        elif choice =="3":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")


main()