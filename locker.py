
class Locker:
    def __init__(self, name, pin):
        self.name = name
        self.__pin = pin
        self.__closed = True
        self.__wrong = 0

    def get_wrong(self):
        return self.__wrong

    def is_closed(self):
        return self.__closed

    def stuck(self):
        return self.__wrong >= 3

    def is_stuck(self):
        return self.stuck()

    def close(self):
        if self.stuck():
            print("Locker stuck.")
        elif self.__closed:
            print("Already closed.")
        else:
            self.__closed = True
            print("Closed.")

    def set_pin(self, pin):
        if self.__closed:
            print("Cannot change pin.")
        else:
            self.__pin = pin
            print("Pin changed.")

    def __str__(self):
        if self.stuck():
            status = "stuck"
        elif self.__closed:
            status = "closed"
        else:
            status = "open"

        return "Locker " + self.name + ": " + status

    def open(self, pin):
        if self.stuck():
            print("Locker stuck.")
        elif not self.__closed:
            print("Already open.")
        elif pin != self.__pin:
            self.__wrong += 1
            print("Wrong pin.")
            if self.stuck():
                print("Locker stuck.")
        else:
            self.__closed = False
            self.__wrong = 0
            print("Open.")


