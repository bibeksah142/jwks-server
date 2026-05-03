import time

requests_log = {}

def is_rate_limited(ip):
    current_time = time.time()

    if ip not in requests_log:
        requests_log[ip] = []

    # keep only last 1 second
    requests_log[ip] = [
        t for t in requests_log[ip] if current_time - t < 1
    ]

    if len(requests_log[ip]) >= 10:
        return True

    requests_log[ip].append(current_time)
    return False