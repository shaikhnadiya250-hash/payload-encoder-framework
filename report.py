def generate_report(original, modified, decoded, method, before, after):

    report = f"""
========== Payload Analysis Report ==========

Original Payload:
{original}

Encoding Method:
{method}

Modified Payload:
{modified}

Decoded Payload:
{decoded}

Detection Before Encoding:
{before}

Detection After Encoding:
{after}

Analysis:
- Encoding Method Used: {method}
- Original detected: {before}
- Modified detected: {after}
- Decoded payload matches original: {original == decoded}

=============================================
"""

    print(report)

    with open("payload_report.txt", "w") as file:
        file.write(report)

    print("Report saved successfully as payload_report.txt")