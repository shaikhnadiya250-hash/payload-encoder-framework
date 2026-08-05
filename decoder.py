import base64
import codecs


def base64_decode(encoded_payload):
    decoded = base64.b64decode(encoded_payload.encode())
    return decoded.decode()


def rot13_decode(payload):
    return codecs.decode(payload, "rot13")


def xor_decode(payload, key=5):
    decoded = ""

    for char in payload:
        decoded += chr(ord(char) ^ key)

    return decoded