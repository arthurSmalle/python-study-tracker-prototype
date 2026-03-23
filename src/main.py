from datetime import datetime 
from Sessie import Sessie
from Todo import Todo
# todo: vak, beschrijving, verwachte_tijdsduur_min, moeilijkheid, prioriteit, deadline
def main():
    nu = datetime.now()
    saus = Sessie(nu, 400, "vak", "saus")
    pint = Todo("pint", "te drinken")
    print(saus)
    saus.to_csv()
    pint.to_csv()


if __name__ == "__main__":
    main()
