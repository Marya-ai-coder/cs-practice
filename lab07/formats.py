def csv_to_records(text: str) -> list[dict]:
    if not text or not text.strip():
        return []

    lines = text.splitlines()
    lines = [line for line in lines if line.strip() != ""]

    if not lines:
        return []

    headers = [h.strip() for h in lines[0].split(",")]

    records = []
    for line in lines[1:]:
        values = [v.strip() for v in line.split(",")]
        record = {}
        for i, header in enumerate(headers):
            record[header] = values[i] if i < len(values) else ""
        records.append(record)

    return records
