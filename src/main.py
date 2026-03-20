from datetime import datetime 
from Sessie import Sessie
def main():
    nu = datetime.now()
    saus = Sessie(nu, 400, "vak", "saus")
    soep = Sessie(nu, 200, "vak", "saus")
    print(saus)
    print(soep)
    saus.to_csv()
    soep.to_csv()


if __name__ == "__main__":
    main()
