import pandas as pd
import datetime

class Sessie:
    vak :str
    sessie_id :int
    start_tijd :datetime.datetime
    tijdsduur_min :int
    beschrijving :str
    vak_df: pd.DataFrame
    werk_map: str = "./"

    def __init__(self, start_tijd :datetime.datetime, tijdsduur_min :int, vak :str, beschrijving :str):
        self.start_tijd = start_tijd
        self.tijdsduur_min = tijdsduur_min # eind tijd word pas ingesteld bij het eindigen van een sessie
        self.vak = vak
        self.beschrijving = beschrijving
        self.sessie_id = hash(str(start_tijd) + beschrijving)
        try:
            self.vak_df = pd.read_csv((self.werk_map + self.vak) + "_sessie.csv")
        except FileNotFoundError:
            print("creating new file")
            open(vak + "_sessie.csv", "w")
            print("initialzing headers...")
            self.vak_df = self._new_dataFrame()
            self.vak_df.to_csv((self.werk_map + self.vak + "_sessie.csv"), index=False)
        except EmptyDataError:
            print("initialzing headers...")
            self.vak_df = self._new_dataFrame()
            self.vak_df.to_csv((self.werk_map + self.vak + "_sessie.csv"), index=False)

    def __str__(self):
        start_tijd = self.start_tijd.strftime("%H:%M:%S - %d/%m/%y")
        eind_tijd = (self.start_tijd + datetime.timedelta(minutes=self.tijdsduur_min)).strftime("%H:%M:%S - %d/%m/%y")

        return f"Start tijd: {start_tijd}\nEind tijd: {eind_tijd}\nVak: {self.vak}\nBeschrijving: {self.beschrijving}\nsessie id: {self.sessie_id}"

    def _new_dataFrame(self) -> pd.DataFrame:
        df :pd.DataFrame = pd.DataFrame({
                "sessie_id": [self.sessie_id],
                "start_tijd": [self.start_tijd],
                "tijdsduur_min": [self.tijdsduur_min],
                "beschrijving": [self.beschrijving]
                })
        return df

    def to_csv(self):
        # kijk als de sessie al in de csv staat (in dat geval update de sessie)
        sessie_bestaat_mask = self.vak_df["sessie_id"] == self.sessie_id
        if sessie_bestaat_mask.any():
            index = sessie_bestaat_mask[sessie_bestaat_mask].index
            self.vak_df[index] = [self.sessie_id] + [self.start_tijd] + [self.tijdsduur_min] + [self.beschrijving]
        else:
            nieuwe_data = self._new_dataFrame()
            self.vak_df = pd.concat([self.vak_df,nieuwe_data], ignore_index=True)
        self.vak_df.to_csv((self.werk_map + self.vak + "_sessie.csv"), index=False)
