from report import generate_report
from encoder import base64_encode, rot13_encode, xor_encode
from decoder import base64_decode, rot13_decode, xor_decode
from detector import detect
from obfuscator import obfuscate_payload
from evasion import evaluate_payload


def main():

    payload = input("Enter Payload: ")

    print("\nChoose Encoding Method:")
    print("1. Base64")
    print("2. ROT13")
    print("3. XOR")

    choice = input("Enter choice: ")


    if choice == "1":
        modified = base64_encode(payload)
        decoded = base64_decode(modified)
        method = "Base64"

    elif choice == "2":
        modified = rot13_encode(payload)
        decoded = rot13_decode(modified)
        method = "ROT13"

    elif choice == "3":
        modified = xor_encode(payload)
        decoded = xor_decode(modified)
        method = "XOR"

    else:
        print("Invalid choice")
        return


    print("\nChoose Obfuscation Method:")
    print("1. None")
    print("2. Random Character Insertion")
    print("3. Split & Concatenate")
    print("4. Reverse Text")
    print("5. Escape Sequence")

    ob_choice = input("Enter choice: ")

    ob_method = "None"


    if ob_choice == "2":
        modified = obfuscate_payload(modified, "random")
        ob_method = "Random Character Insertion"

    elif ob_choice == "3":
        modified = obfuscate_payload(modified, "split")
        ob_method = "Split & Concatenate"

    elif ob_choice == "4":
        modified = obfuscate_payload(modified, "reverse")
        ob_method = "Reverse Text"

    elif ob_choice == "5":
        modified = obfuscate_payload(modified, "escape")
        ob_method = "Escape Sequence"


    # Evasion analysis
    analysis_result = evaluate_payload(payload, modified)

    detected_before = analysis_result["Original Detection"]
    detected_after = analysis_result["Modified Detection"]


    print("\n========== RESULTS ==========")

    print("\nOriginal Payload:")
    print(payload)

    print("\nEncoding Method:")
    print(method)

    print("\nObfuscation Method:")
    print(ob_method)

    print("\nModified Payload:")
    print(modified)

    print("\nDecoded Payload:")
    print(decoded)

    print("\nDetection Before Encoding:")
    print(detected_before)

    print("\nDetection After Encoding:")
    print(detected_after)

    print("\nDetection Analysis:")
    print(analysis_result)

    print("\n=============================")


    generate_report(
        payload,
        modified,
        decoded,
        method + " + " + ob_method,
        detected_before,
        detected_after
    )


if __name__ == "__main__":
    main()