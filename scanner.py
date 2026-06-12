from pathlib import Path
from signatures import SIGNATURES, EXTENSION_MAPPING
from hashing import calculate_sha256
from entropy import (
    calculate_entropy,
    classify_entropy,
    print_entropy_reference,
    interpret_entropy
)
from risk import assess_risk
def get_magic_number(file_path, num_bytes=8):
    """
    Reads the first few bytes of a file and returns them as hex.
    """

    with open(file_path, "rb") as file:
        header = file.read(num_bytes)

    return header.hex().upper()

def detect_file_type(magic_number):
    """
    Match file signatures against known magic numbers.
    """

    for signature, file_type in SIGNATURES.items():

        if magic_number.startswith(signature):
            return file_type

    return "Unknown"

def check_extension(file_path, detected_type):
    extension = Path(file_path).suffix.lower()

    expected_type = EXTENSION_MAPPING.get(extension)

    if expected_type is None:
        return "Unknown Extension", False

    return expected_type, expected_type == detected_type

def main():
    file_path = input("Enter file path: ")


    if not Path(file_path).exists():
        print("File not found!")
        return

    magic_number = get_magic_number(file_path)

    formatted_magic = " ".join(
        magic_number[i:i+2]
        for i in range(0, len(magic_number), 2)
    )

    file_type = detect_file_type(magic_number)
    sha256_hash = calculate_sha256(file_path)
    entropy = calculate_entropy(file_path)
    classification, interpretation = interpret_entropy(
    entropy,
    file_type
    )

    expected_type, matches = check_extension(
    file_path,
    file_type
    )
    risk_level, reasons = assess_risk(
    file_type,
    matches,
    entropy
    )

    print(f"\nFile: {Path(file_path).name}")
    print(f"Extension: {Path(file_path).suffix}")
    print(f"Magic Number: {formatted_magic}")
    print(f"Detected Type: {file_type}")
    
    print(f"SHA256: {sha256_hash}")
    if matches:
            print("\n[OK] Extension matches file signature.")
    else:
        print("\n[WARNING] Extension mismatch detected!")
        print(f"Expected: {expected_type}")
        print(f"Actual: {file_type}")
    
    print(f"\nEntropy: {entropy}/8.0")
    print(f"Entropy Rating: {classification}")
    print(f"Analysis: {interpretation}")
    

    print_entropy_reference()
    print("\nRisk Assessment")
    print("-" * 40)
    print(f"Risk Level: {risk_level}")

    print("\nReasons:")
    for reason in reasons:
        print(f"- {reason}")

if __name__ == "__main__":
    main()