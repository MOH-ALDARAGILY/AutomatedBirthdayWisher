import pandas as pd
from datetime import datetime


class DataSheet:
    def __init__(self, file_path):
        if file_path.is_file():
            try:
                self._data_df = pd.read_csv(file_path)
            except Exception as error:
                print(f"An unexpected error occurred: {error}")

    @property
    def birthday_recipients(self):
        self._data_df["date_of_birth"] = pd.to_datetime(self._data_df["date_of_birth"])
        recipients_df = self._data_df[
            self._data_df["date_of_birth"] == pd.to_datetime(datetime.now().date())
        ]
        return recipients_df.to_dict(orient="records")
