SIGNATURES = {
    # Images
    "FFD8FF": "JPEG Image",
    "89504E47": "PNG Image",
    "47494638": "GIF Image",
    "424D": "BMP Image",
    "49492A00": "TIFF Image",
    "4D4D002A": "TIFF Image",
    "52494646": "WEBP Image",  

    # Documents
    "25504446": "PDF Document",
    "D0CF11E0A1B11AE1": "Microsoft Office Legacy Document (.doc/.xls/.ppt)",
    "504B0304": "ZIP-Based Format (DOCX/XLSX/PPTX/JAR/APK/ZIP)",

    # Archives
    "504B0304": "ZIP Archive",
    "526172211A0700": "RAR Archive",
    "526172211A070100": "RAR v5 Archive",
    "377ABCAF271C": "7-Zip Archive",
    "1F8B08": "GZIP Archive",
    "425A68": "BZIP2 Archive",
    "FD377A585A00": "XZ Archive",
    "7573746172": "TAR Archive",

    # Executables
    "4D5A": "Windows PE Executable",
    "7F454C46": "Linux ELF Executable",
    "CAFEBABE": "Java Class File",
    "FEEDFACE": "Mach-O Executable",
    "FEEDFACF": "Mach-O 64-bit Executable",
    "CEFAEDFE": "Mach-O Reverse Endian",
    "CFFAEDFE": "Mach-O 64-bit Reverse Endian",

    # Mobile
    "504B0304": "APK/JAR/ZIP Container",

    # Audio
    "494433": "MP3 Audio",
    "FFFB": "MP3 Audio",
    "52494646": "WAV Audio",
    "664C6143": "FLAC Audio",
    "4F676753": "OGG Audio",
    "4D546864": "MIDI Audio",

    # Video
    "0000001866747970": "MP4 Video",
    "0000002066747970": "MP4 Video",
    "1A45DFA3": "MKV/WebM Video",
    "52494646": "AVI Video",

    # Scripts / Text
    "2321": "Script File (Shebang)",
    "3C3F786D6C": "XML File",
    "7B5C727466": "RTF Document",

    # Email / Forensics
    "46726F6D20": "MBOX Email Archive",
    "44656C69766572792D646174653A": "Email Message",

    # Databases
    "53514C69746520666F726D6174203300": "SQLite Database",

    # Memory Dumps / Forensics
    "5041474544554D50": "Windows Memory Dump",

    # Certificates
    "2D2D2D2D2D424547494E204345525449464943415445": "PEM Certificate",

    # Disk Images
    "454E43525950544653": "Encrypted File System",
}

EXTENSION_MAPPING = {
    ".jpg": "JPEG Image",
    ".jpeg": "JPEG Image",
    ".png": "PNG Image",
    ".gif": "GIF Image",
    ".bmp": "BMP Image",

    ".pdf": "PDF Document",

    ".zip": "ZIP Archive",
    ".rar": "RAR Archive",
    ".7z": "7-Zip Archive",

    ".exe": "Windows PE Executable",
    ".dll": "Windows PE Executable",

    ".mp3": "MP3 Audio",
    ".wav": "WAV Audio",

    ".mp4": "MP4 Video",
    ".mkv": "MKV/WebM Video",

    ".elf": "Linux ELF Executable"
}