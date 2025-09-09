from datetime import datetime

def transform_doc(d: dict) -> dict:
    d = d.copy()
    d["id"] = str(d.pop("_id"))
    # ensure datetime serialization
    if isinstance(d.get("timestamp"), (int, float)):
        d["timestamp"] = datetime.fromtimestamp(d["timestamp"])
    return d
