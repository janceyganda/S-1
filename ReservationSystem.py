
import os
from reservation import Reservation

class ReservationSystem:
    def __init__(self):
        self.reservations = []
        self.max_reservations = 20
        self.file_path = "reservations.txt"

    def load_reservations(self):
        if os.path.exists(self.file_path):
            with open(self.file_path, "r") as file:
                for line in file:
                    line = line.strip()
                    if line:
                        self.reservations.append(Reservation.from_string(line))

    def save_reservations(self):
        print(f"Saving {len([r for r in self.reservations if not r.cancelled])} reservations to {os.path.abspath(self.file_path)}")
        with open(self.file_path, "w") as file:
            for reservation in self.reservations:
                if not reservation.cancelled:
                    file.write(reservation.to_string() + "\n")

    def make_reservation(self):
        if len(self.reservations) >= self.max_reservations:
            print("Sorry, we cannot accept more reservations at this time.")
            return

        try:
            name = input("Enter your name: ")
            date = input("Enter reservation date (YYYY-MM-DD): ")
            time = input("Enter reservation time (HH:MM): ")
            phone_number = input("Enter your phone number: ")
            party_size = int(input("Enter the number of people in your party: "))

            reservation = Reservation(name, date, time, phone_number, party_size)
            self.reservations.append(reservation)
            self.save_reservations()
            print("Reservation made successfully!")
        except ValueError:
            print("Invalid input. Please enter a valid number for party size.")

    def view_reservations(self, show_cancelled=False):
        """Display all reservations"""
        active_reservations = [r for r in self.reservations if not r.cancelled or show_cancelled]

        if not active_reservations:
            print("No reservations found.")
            return

        print(f"\nViewing {'All ' if show_cancelled else ''}Reservations:")
        for reservation in active_reservations:
            reservation.display()

    def search_reservation(self, name=None):
        """Search for reservations by name"""
        if name is None:
            name = input("Enter the name to search: ")

        found = [r for r in self.reservations if r.name.lower() == name.lower() and not r.cancelled]

        if not found:
            print(f"No active reservation found for '{name}'.")
            return []

        print(f"\nFound reservations for '{name}':")
        for reservation in found:
            reservation.display()
        return found

    def display_menu(self):
        print("\nReservation Menu")
        print("1. Make a Reservation")
        print("2. View Reservations")
        print("3. Search Reservation")
        print("4. Cancel Reservation")
        print("5. Search Cancelled Reservation")
        print("6. Delete Reservation")
        print("7. Exit")

    def run(self):
        print("Welcome to the Restaurant Reservation System!")
        while True:
            self.display_menu()
            choice = input("Enter your choice: ")

            if choice == "1":
                self.make_reservation()
            elif choice == "2":
                self.view_reservations()
            elif choice == "3":
                self.search_reservation()
            #elif choice == "4":
                self.cancel_reservation()
            #elif choice == "5":
                #self.search_cancelled_reservation()
            #elif choice == "6":
                #self.delete_reservation()
            elif choice == "7":
                print("Thank you for using the Reserving in our Restaurant!")
                break
            else:
                print("Invalid choice. Please try again.")


def main():
    system = ReservationSystem()
    system.run()


if __name__ == "__main__":
    main()
    