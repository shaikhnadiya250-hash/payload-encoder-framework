import base64
import codecs


def base64_encode(payload):
    encoded = base64.b64encode(payload.encode())
    return encoded.decode()


def rot13_encode(payload):
    return codecs.encode(payload, "rot13")


def xor_encode(payload, key=5):
    encoded = ""

    for char in payload:
        encoded += chr(ord(char) ^ key)

    return encoded