from abc import abstractmethod, ABC



class View(ABC):
    @abstractmethod
    def show_contacts(self, records):
        pass

    @abstractmethod
    def show_message(self, message):
        pass

    @abstractmethod
    def show_phone(self, phone):
        pass

    @abstractmethod
    def birthday_next(self, birthday):
        pass

    @abstractmethod
    def show_birthday(self, birthday_user):
        pass

    @abstractmethod
    def show_help(self, commands):
        pass


class ConsoleView(View):
    def show_contacts(self, records):
        if not records:
            return 'AddressBook is clean'
        for record in records:
           print(record)

    def show_message(self, message):
        print(message)

    def show_phone(self, phones):
        print(phones)

    def birthday_next(self, birthday):
        print(birthday)

    def show_birthday(self, birthday_user):
        print(birthday_user)

    def show_help(self, commands):
        for command in commands:
            print(command)