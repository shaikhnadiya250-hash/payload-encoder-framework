from detector import detect


def evaluate_payload(original, modified):

    original_result = detect(original)
    modified_result = detect(modified)

    result = {
        "Original Detection": original_result,
        "Modified Detection": modified_result,
        "Changed Result": original_result != modified_result
    }

    return result


def display_result(result):

    print("\n========== Detection Analysis ==========")

    print("Original Payload Detection:")
    print(result["Original Detection"])

    print("\nModified Payload Detection:")
    print(result["Modified Detection"])

    print("\nDetection Result Changed:")
    print(result["Changed Result"])

    print("========================================")