import json
from driver import Driver


class Championship:

    def __init__(self):

        self.drivers = []

        self.load_drivers()

        for driver_data in self.drivers_data:
            driver = Driver(
                driver_data["name"],
                driver_data["team"],
                driver_data["number"]
            )

            self.drivers.append(driver)

    def load_drivers(self):

        with open("driver.json", "r") as file:
            self.drivers_data = json.load(file)

    def save_drivers(self):

        with open("driver.json", "w") as file:
            json.dump(self.drivers_data, file, indent=4)

    def show_drivers(self):

        if not self.drivers:
            print("No drivers found!!")
            return

        for driver in self.drivers:
            driver.introduce()

    def add_driver(self):

        driver_name = input("Enter the name of the driver: ")
        team_name = input("Enter the team name: ")

        try:
            number = int(input("Enter the driver number: "))

        except ValueError:
            print("Invalid driver number. Please enter a valid integer.")
            return

        finally:
            print("Driver number validation complete.")

        if not Driver.is_number_valid(number):
            print("Invalid driver number.")
            return

        elif Driver.number_exists(self.drivers, number):
            print("Driver number already exists.")
            return

        new_driver = Driver(driver_name, team_name, number)

        self.drivers.append(new_driver)

        new_driver_data = {
        "name": driver_name,
        "team": team_name,
        "number": number
        }

        self.drivers_data.append(new_driver_data)

        self.save_drivers()

        print("Driver added successfully!")

    def search_driver(self):

        name_to_search = input("Enter the name of the driver to search: ")

        found_driver = False

        for driver in self.drivers:

            if driver.name.lower() == name_to_search.lower():

                print("Driver Found!")
                driver.introduce()

                found_driver = True
                break

        if not found_driver:
            print("No Driver Found!!")

    def update_driver(self):

        name_to_search = input("Enter the driver name to update: ")

        found_driver = False

        for index, driver in enumerate(self.drivers):

            if driver.name.lower() == name_to_search.lower():

                print("Driver Found!")
                driver.introduce()

                new_name = input("Enter new name: ")
                new_team = input("Enter new team: ")

                try:
                    new_number = int(input("Enter new driver number: "))

                except ValueError:
                    print("Invalid number.")
                    return

                if not Driver.is_number_valid(new_number):
                    print("Invalid driver number.")
                    return

                if new_number != driver.number and Driver.number_exists(self.drivers, new_number):
                    print("Driver number already exists.")
                    return

                driver.name = new_name
                driver.team = new_team
                driver.number = new_number

                self.drivers_data[index]["name"] = new_name
                self.drivers_data[index]["team"] = new_team
                self.drivers_data[index]["number"] = new_number

                self.save_drivers()

                print("Driver updated successfully!")

                found_driver = True
                break

        if not found_driver:
            print("Driver not found!")

    def delete_driver(self):

        name_to_search = input("Enter the driver name to delete: ")

        found_driver = False

        for index, driver in enumerate(self.drivers):

            if driver.name.lower() == name_to_search.lower():

                print("Driver Found!")
                driver.introduce()

                confirm = input("Are you sure? (y/n): ").lower()

                if confirm != "y":
                    print("Deletion cancelled.")
                    return

                self.drivers.pop(index)

                self.drivers_data.pop(index)

                self.save_drivers()

                print("Driver deleted successfully!")

                found_driver = True
                break

        if not found_driver:
            print("Driver not found!")