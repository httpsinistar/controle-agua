import random
from colorama import Fore, Style

niveis = [1, 2, 3, 4, 5]
situacao = random.choice(niveis)

print("=" * 5, "NÍVEL DO RESERVATÓRIO: ", situacao, "=" * 5)

match situacao:
    case 1:
        print(Fore.RED + "Água muito baixa. Estado CRÍTICO!")
    case 2:
        print(Fore.YELLOW + "Água em nível baixo.")
    case 3:
        print(Fore.GREEN + "Água em nível médio.")
    case 4:
        print(Fore.CYAN + "Água em nível alto.")
    case 5:
        print(Fore.BLUE + "Água muito alta. Estado de ALERTA!")

print(Style.RESET_ALL + "=" * 37)