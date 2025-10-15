# Peça ao usuário um ano e verifique se ele é bissexto.
# (Um ano é bissexto se for divisível por 4 e não for por 100, ou se for divisível por 400.)

import calendar
anobissexto = int(input("Digite o ano: "))
if calendar.isleap(anobissexto):
    print(f"{anobissexto} e um ano bissexto")
else:
    print(f"{anobissexto} não é um ano bissexto")