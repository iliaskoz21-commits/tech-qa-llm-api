import time
from fastapi import HTTPException

VISIT_RECORD = {}
LIMIT = 5  # requests
PER_SECONDS = 60  # per minute

def rate_limiter(client_ip: str):
    now = time.time()
    record = VISIT_RECORD.get(client_ip, [])
    record = [t for t in record if now - t < PER_SECONDS]
    if len(record) >= LIMIT:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
    record.append(now)
    VISIT_RECORD[client_ip] = record
