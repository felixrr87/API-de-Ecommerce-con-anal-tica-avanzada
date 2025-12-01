import pandas as pd

class Database:
    def __init__(self, csv_path: str):
        self.df = pd.read_csv(csv_path)

    def get_dataframe(self):
        return self.df


# Instancia global (se carga solo una vez)
db = Database("data/ecommerce_full.csv")
