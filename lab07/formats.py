import json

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


def parse_settings(lines: list[str]) -> dict:
    result = {}
    current_list_key = None

    for raw in lines:
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue

        stripped = line.strip()

        if stripped.startswith("- "):
            if current_list_key is not None:
                result[current_list_key].append(_convert(stripped[2:].strip()))
            continue

        if ":" not in stripped:
            continue

        key, _, value = stripped.partition(":")
        key = key.strip()
        value = value.strip()

        if value == "":
            result[key] = []
            current_list_key = key
        else:
            result[key] = _convert(value)
            current_list_key = None

    return result


def _convert(value: str):
    if value == "true" or value == "yes":
        return True
    if value == "false" or value == "no":
        return False
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        pass
    return value


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    result = []
    for row in rows:
        merged = dict(row)
        lookup = row.get(key)
        if lookup in extra:
            for k, v in extra[lookup].items():
                if k not in row:
                    merged[k] = v
        result.append(merged)
    return result


def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, sort_keys=True, indent=2)
