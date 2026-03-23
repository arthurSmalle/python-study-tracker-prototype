import pandas as pd
import datetime

# moeilijkheid referentie
# 0: heel makkelijk
# 2: routine
# 5: nog geen routine maar geen grote uitdaging
# 10: helemaal nieuw
# 15: helemaal nieuw en lijkt moeilijk

class Todo:
    vak :str
    sessie_id :int
    verwachte_tijdsduur_min :int
    moeilijkheid: int # 0 makkelijk, hoger = moeilijk
    prioriteit: int # 0 laag hoger, hoger = meer prioriteit
    deadline: datetime.datetime # default (geen deadline: 2005/04/06
    beschrijving :str
    vak_df: pd.DataFrame
    werk_map: str = "./"

    # in de init op basis van parameters andere invullen (makkelijker taken beschrijven)
    def __init__(self, vak :str, beschrijving :str, verwachte_tijdsduur_min :int = 0,  moeilijkheid :int = -1, prioriteit :int = 50, deadline :datetime.datetime = datetime.datetime(year=2005,month=4,day=6)) -> None:
        self.sessie_id = hash(str(datetime.datetime.now()) + vak)
        self.vak = vak
        self.verwachte_tijdsduur_min = verwachte_tijdsduur_min
        self.moeilijkheid = moeilijkheid
        self.prioriteit = prioriteit 
        self.deadline = deadline
        self.beschrijving = beschrijving
        
        # makkelijke todo om in het werk "te rollen"
        if verwachte_tijdsduur_min == 0:
            self.prioriteit =  70
            self.moeilijkheid = 0
        
        # maak een nieuwe df en nieuwe file als er nog geen file is
        # of lees de bestaande file in en maak hieruit een df
        try:
            self.vak_df = pd.read_csv((self.werk_map + self.vak) + "_todo.csv")
        except FileNotFoundError:
            print("creating new file")
            open(vak + "_todo.csv", "w")
            print("initialzing headers...")
            self.vak_df = self._new_dataFrame()
            self.vak_df.to_csv((self.werk_map + self.vak + "_todo.csv"), index=False)
        except EmptyDataError:
            print("initialzing headers...")
            self.vak_df = self._new_dataFrame()
            self.vak_df.to_csv((self.werk_map + self.vak + "_todo.csv"), index=False)


    def _new_dataFrame(self) -> pd.DataFrame:
        df :pd.DataFrame = pd.DataFrame({
                "sessie_id": [self.sessie_id],
                "verwachte_tijdsduur_min": [self.verwachte_tijdsduur_min],
                "moeilijkheid" : [self.moeilijkheid],
                "prioriteit" : [self.prioriteit],
                "deadline" : [self.deadline],
                "beschrijving": [self.beschrijving]
                })
        return df

    def to_csv(self):
        # kijk als de sessie al in de csv staat (in dat geval update de sessie)
        sessie_bestaat_mask = self.vak_df["sessie_id"] == self.sessie_id
        if sessie_bestaat_mask.any():
            index = sessie_bestaat_mask[sessie_bestaat_mask].index
            self.vak_df[index] = [self.sessie_id] + [self.verwachte_tijdsduur_min] + [self.moeilijkheid] + [self.prioriteit] + [self.deadline] + [self.deadline] + [self.beschrijving]
        else:
            nieuwe_data = self._new_dataFrame()
            self.vak_df = pd.concat([self.vak_df,nieuwe_data], ignore_index=True)
        self.vak_df.to_csv((self.werk_map + self.vak + "_todo.csv"), index=False)
