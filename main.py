import colorama
from colorama import Fore, Back, Style, init

init(autoreset=True)


def show(title, obj, color):
    names = [name for name in dir(obj) if not name.startswith("_")]
    print(color + f"{title}: " + ", ".join(names))


show("Модуль", colorama, Fore.CYAN)
show("Текст", Fore, Fore.YELLOW)
show("Фон", Back, Fore.MAGENTA)
show("Стили", Style, Fore.GREEN)
print(Back.GREEN + Fore.BLACK + Style.BRIGHT + " Готово! ")
