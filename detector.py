SIGNATURES = [
    "cmd.exe",
    "powershell",
    "<script>",
    "eval",
    "alert"
]

def detect(payload):
    payload = payload.lower()

    for sig in SIGNATURES:
        if sig.lower() in payload:
            return True

    return False