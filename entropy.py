import math
from collections import Counter


def calculate_entropy(file_path):

    with open(file_path, "rb") as file:
        data = file.read()

    if len(data) == 0:
        return 0

    byte_counts = Counter(data)

    entropy = 0

    for count in byte_counts.values():

        probability = count / len(data)

        entropy -= probability * math.log2(probability)

    return round(entropy, 2)
def classify_entropy(entropy):
    
    if entropy < 3:
        return "Very Low (Empty / Simple Data)"

    elif entropy < 5:
        return "Low (Plain Text, Logs)"

    elif entropy < 6.5:
        return "Moderate (Documents, PDFs)"

    elif entropy < 7.5:
        return "High (Images, Media Files)"

    else:
        return "Very High (Compressed, Packed, Encrypted)"
def interpret_entropy(entropy, file_type):
    
    compressed_types = [
        "MP3 Audio",
        "JPEG Image",
        "PNG Image",
        "MP4 Video",
        "ZIP Archive",
        "RAR Archive",
        "7-Zip Archive"
    ]

    if file_type in compressed_types:

        if entropy >= 7.5:
            return (
                "Very High",
                "High entropy is expected for this compressed file type."
            )

    if "Executable" in file_type:

        if entropy >= 7.5:
            return (
                "Very High",
                "Potentially packed or encrypted executable."
            )

    return (
        classify_entropy(entropy),
        "Entropy appears normal for this file type."
    )
def print_entropy_reference():
    print("\nEntropy Reference Table")
    print("-" * 50)
    print("0.0 - 3.0   : Very Low (Empty / Simple Data)")
    print("3.0 - 5.0   : Low (Plain Text, Logs)")
    print("5.0 - 6.5   : Moderate (Documents, PDFs)")
    print("6.5 - 7.5   : High (Images, Media Files)")
    print("7.5 - 8.0   : Very High (Compressed, Packed, Encrypted)")
    print("-" * 50)