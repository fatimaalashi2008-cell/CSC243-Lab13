


class Garage:
    def __init__(self, name, cars):
        self.name = name
        self.__cars = cars
        self.__open = False
        self.__moves = 0

    def get_cars(self):
        return self.__cars

    def get_moves(self):
        return self.__moves

    def is_open(self):
        return self.__open

    def open_door(self):
        if self.__open:
            print("Already open.")
        else:
            self.__open = True
            print("Door open.")

    def close_door(self):
        if not self.__open:
            print("Already closed.")
        else:
            self.__open = False
            print("Door closed.")

    def __str__(self):
        if self.__open:
            status = "open"
        else:
            status = "closed"

        return "Garage " + self.name + ": " + str(self.__cars) + " cars, " + status

    def door_ok(self):
        return self.__open

    def space_ok(self, n):
        return self.__cars + n <= 6

    def cars_ok(self, n):
        return n <= self.__cars

    def ready_in(self, n):
        return self.door_ok() and self.space_ok(n)

    def can_enter(self, n):
        return self.ready_in(n)

    def enter(self, n):
        if n <= 0:
            print("Invalid number.")
        elif not self.door_ok():
            print("Door closed.")
        elif not self.space_ok(n):
            print("Garage full.")
        else:
            self.__cars += n
            self.__moves += 1
            print("In:", n, "car(s).")

    def leave(self, n):
        if n <= 0:
            print("Invalid number.")
        elif not self.door_ok():
            print("Door closed.")
        elif not self.cars_ok(n):
            print("Not enough cars.")
        else:
            self.__cars -= n
            self.__moves += 1
            print("Out:", n, "car(s).")


