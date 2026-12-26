RESERVED_NAMES = {"CON", "PRN", "AUX", "NUL",  *(f"COM{i}" for i in range(1, 10)), *(f"LPT{i}" for i in range(1, 10))}
INVALID_CHARS = {"<", ">", ":", "\"", "/", "\\", "|", "?", "*"}

def validate_filename(filename : str):
    clean_name = filename.split(".", 1)[0].rstrip(" .").upper()

    if not filename or any(0 <= ord(char) <= 31 for char in filename) or filename.endswith((".", " ")) or clean_name in RESERVED_NAMES or any(char in filename for char in INVALID_CHARS):
        raise ValueError(f"Invalid windows filename {filename}")

def handle_existing_filename(filename : str, count) -> str:
    name, ext = filename.split(".", 1)

    return name + f"({count})." + ext