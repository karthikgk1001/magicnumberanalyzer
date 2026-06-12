def assess_risk(file_type, extension_matches, entropy):
    
    risk_level = "Low"
    reasons = []

    compressed_types = {
        "MP3 Audio",
        "JPEG Image",
        "PNG Image",
        "MP4 Video",
        "ZIP Archive",
        "RAR Archive",
        "7-Zip Archive"
    }

    executable_types = {
        "Windows PE Executable",
        "Linux ELF Executable"
    }

    # Extension mismatch
    if not extension_matches:
        risk_level = "Medium"
        reasons.append("Extension does not match file signature")

    # Executable detected
    if file_type in executable_types:
        risk_level = "Medium"
        reasons.append("Executable file detected")

        if entropy >= 7.5:
            risk_level = "High"
            reasons.append(
                "High entropy executable may be packed or encrypted"
            )

    # Compressed file types
    elif file_type in compressed_types:

        if entropy >= 7.5:
            reasons.append(
                "High entropy is normal for compressed media/archive files"
            )

    # Unknown file type
    elif file_type == "Unknown":
        risk_level = "Medium"
        reasons.append("Unknown file type")

    if not reasons:
        reasons.append("No suspicious indicators detected")

    return risk_level, reasons