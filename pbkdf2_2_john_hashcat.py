#!/bin/env python
import re
import base64
import sys

# Ansi Color codes
RED = "\033[0;31m"
GREEN = "\033[0;32m"
BLUE = "\033[0;34m"
PURPLE = "\033[0;35m"
UNBOLD = "\033[22m"
BOLD = "\033[1m"
END = "\033[0m"

# RegEx to match the hash
REGEX = r"^pbkdf2:([0-9a-zA-Z]+):([0-9]+)\$([0-9a-zA-Z]+)\$([0-9a-fA-F]+)$"

# Strings to format the final hashes
JOHN_FORMAT = "$pbkdf2-{algorithm}${rounds}${salt}${hash}"
HASHCAT_FORMAT = "{algorithm}:{rounds}:{salt}:{hash}"

# Commands
JOHN_COMMAND = "john --format=pbkdf2-hmac-sha256 -w=<wordlist> <hash_file>"
HASHCAT_COMMAND = "hashcat -a0 -m10900 <hashfile> <wordlist>"

TOOLS_FORMATS = {
    "john": JOHN_FORMAT, 
    "hashcat": HASHCAT_FORMAT
}

TOOLS_COMMANDS = {
    "john": JOHN_COMMAND,
    "hashcat": HASHCAT_COMMAND
}

# Parse the hash and fetch its different parts
def parse_input(input):
    match = re.fullmatch(REGEX, input)
    
    if match:
        algorithm, rounds, raw_salt, raw_hash = match.groups()

        salt = base64.b64encode(raw_salt.encode()).decode()
        hash = base64.b64encode(bytes.fromhex(raw_hash)).decode()

        return {
            "algorithm": algorithm,
            "rounds": rounds,
            "salt": salt,
            "hash": hash
        }

    return None

def main():
    if len(sys.argv) !=2 :
        print(f"{RED}\nYou must specify a hash to convert")
        print(f"Usage : {BOLD}{sys.argv[0]} '<hash>'{UNBOLD}")
        print(f"Make sure to put the hash between quotes ( like this '<hash>' )\nto avoid characters like $ being misinterpreted by your shell\n{END}")
        exit(1)

    initial = sys.argv[1]

    values = parse_input(initial)

    if not values:
        print(f"\n{RED}Wrong Hash Format\nThe hash should look like {BOLD}pbkdf2:<algorithm>:<rounds>$<salt>$<hex_hash>{END}\n")
        exit(1)

    print(f"{GREEN}\n----------------SUCESS----------------------")
    for key , value in TOOLS_FORMATS.items():
        final_format =  value.format( algorithm = values["algorithm"], rounds = values["rounds"], salt = values["salt"], hash = values["hash"])
        print(f"{key.upper()} : {BLUE}{BOLD}{final_format}{UNBOLD}{GREEN}")
        print(f"\tCommand : {PURPLE}{BOLD}{TOOLS_COMMANDS[key]}{UNBOLD}{GREEN}\n")
    print(f"\n{END}")

if __name__ == "__main__":
    main()
