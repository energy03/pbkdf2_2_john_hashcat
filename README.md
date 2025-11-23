# pbkdf2_2_john_hashcat

A tiny CLI utility that converts a custom `pbkdf2`-style string into formats
usable by `john` and `hashcat`, and prints example commands you can copy-paste.

## Purpose

The script `pbkdf2_2_john_hashcat.py` accepts a single argument of the form:

```
pbkdf2:<algorithm>:<rounds>$<salt>$<hex_hash>
```

It validates the input, base64-encodes the salt and binary hash, then prints
formatted strings for `john` and `hashcat` plus example commands.

## Quick usage

Make sure Python 3 is installed. Quote the argument in  any shell so `$` isn't
expanded by the shell:

```bash
./pbkdf2_2_john_hashcat.py 'pbkdf2:sha256:100000$mysalt$5d41402abc'
```

If the input matches the expected pattern you'll see two formatted outputs and
example commands, e.g.:

```
JOHN : $pbkdf2-sha256$100000$<salt_b64>$<hash_b64>
Command : john --format=pbkdf2-hmac-sha256 -w=<wordlist> <hash_file>

HASHCAT : sha256:100000:<salt_b64>:<hash_b64>
Command : hashcat -a0 -m10900 <hashfile> <wordlist>
```