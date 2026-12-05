
import re
import pandas as pd

from record_lookup import load_records, get_patient_records, get_vaccine_records
from missing_checker import find_missing_entries


class VaccinationChatbot:

    def __init__(self):
        self.df = load_records()
        self.current_patient = None

    def respond(self, user_message):

        text = user_message.strip().lower()

        # Handle empty input
        if not text:
            return "Please enter a message or patient ID."

        # Handle greetings
        if text in ["hello", "hi", "hey", "good morning", "good afternoon"]:
            return "Please enter a patient ID first, such as P1001."

        # Detect patient ID
        patient_match = re.search(r"\bP\d{4}\b", user_message.upper())

        if patient_match:

            patient_id = patient_match.group()

            records = get_patient_records(patient_id, self.df)

            # Handle invalid patient ID
            if records.empty:
                return "Patient ID not found. Please enter a valid ID such as P1001."

            # Store patient context
            self.current_patient = patient_id

            return (
                f"Vaccination records for {patient_id}:\n"
                + records.to_string(index=False)
            )

        # Check whether a patient ID has been selected
        if self.current_patient is None:
            return "Please enter a patient ID first, such as P1001."

        # Retrieve current patient's records
        records = get_patient_records(self.current_patient, self.df)

        # Handle missing-entry questions
        if "missing" in text:

            missing = find_missing_entries(records)

            if missing.empty:
                return f"No missing record entries found for {self.current_patient}."

            missing_vaccines = ", ".join(
                missing["vaccine"].astype(str).tolist()
            )

            return (
                f"Missing record entries for {self.current_patient}: "
                f"{missing_vaccines}. "
                "These entries are flagged for administrative review. "
                "A missing entry does not confirm that a vaccination was not given."
            )

        # Handle summary requests
        if "summary" in text:

            missing = find_missing_entries(records)

            total = len(records)
            missing_count = len(missing)
            recorded_count = total - missing_count

            return (
                f"Summary for {self.current_patient}:\n"
                f"Total entries: {total}\n"
                f"Recorded entries: {recorded_count}\n"
                f"Missing entries: {missing_count}\n\n"
                + records.to_string(index=False)
            )

        # Handle vaccine-related follow-up questions
        vaccines = self.df["vaccine"].dropna().unique()

        for vaccine in vaccines:

            if str(vaccine).lower() in text:

                vaccine_records = get_vaccine_records(
                    self.current_patient,
                    vaccine,
                    self.df
                )

                if vaccine_records.empty:
                    return (
                        f"No {vaccine} records found for "
                        f"{self.current_patient}."
                    )

                return (
                    f"{vaccine} records for {self.current_patient}:\n"
                    + vaccine_records.to_string(index=False)
                )

        # Handle unknown questions
        return (
            "I could not understand your question. "
            "You can ask me to check a patient, view a vaccine record, "
            "identify missing entries, or show a summary."
        )

      

            
