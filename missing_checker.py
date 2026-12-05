
def find_missing_entries(records):
    return records[
        records["record_status"].str.lower() == "missing entry"
    ]
