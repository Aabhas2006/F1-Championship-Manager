import json
from driver import driver
from championship import championship

print("============================")
print("🏎️ F1 DRIVER MANAGER")
print("============================")

while True:

    print("1. Show Drivers")
    print("2. Add Driver")
    print("3. Search Driver ")
    print("4. Update Driver")
    print("5. Delete Driver")
    print("-----------------------")
    print("6. Create Race")
    print("7. Record Race Results")
    print("8. Show Driver Standings")
    print("9. Show Constructors Standings")
    print("10. Exit")

    choice = input("Choose an option : ")

    if choice == "1":
        print("Showing all drivers...")

        championship.show_drivers()

    elif choice == "2":
        print("Add your FAV driver...")

        championship.add_driver()

    elif choice == "3":
        print("Search your FAV driver...")

        championship.search_driver()

    
