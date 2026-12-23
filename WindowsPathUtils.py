RESERVED_NAMES = {"CON", "PRN", "AUX", "NUL",  *(f"COM{i}" for i in range(1, 10)), *(f"LPT{i}" for i in range(1, 10))}
INVALID_CHARS = {"<", ">", ":", "\"", "/", "\\", "|", "?", "*"}

def validate_filename(name : str):
    clean_name = name.split(".", 1)[0].rstrip(" .").upper()

    if not name or any(0 <= ord(char) <= 31 for char in name) or name.endswith((".", " ")) or clean_name in RESERVED_NAMES or any(char in name for char in INVALID_CHARS):
        raise ValueError(f"Invalid windows filename {name}")