
import pandas as pd

def load_records(filename="vaccination_records.csv"):
    return pd.read_csv(filename)

def get_patient_records(patient_id, df):
    patient_id = patient_id.upper().strip()
    return df[df["patient_id"] == patient_id]

def get_vaccine_records(patient_id, vaccine, df):
    patient_id = patient_id.upper().strip()
    vaccine = vaccine.strip().lower()

    records = df[
        (df["patient_id"] == patient_id) &
        (df["vaccine"].str.lower() == vaccine)
    ]

    return records
