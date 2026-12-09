# Hash Integrity Checker

A small Python tool that fingerprints a file with SHA-256 so any change to the file is detectable.

## How it works
- Reads the file as bytes
- Computes its SHA-256 hash with Python's `hashlib`
- Prints the 64-character hex digest (256 bits)

## Run it
`python3 check_hash.py secret.txt`

## What I proved
Original hash: `32cc99505d27ca074848b9d9fabdc3c236dd15ca14e151d56a7b2d886c5f197f`

Changing a single character (`here` to `here!`) produced a completely different hash: `6dba635d55c7293bc3a073be366448b52b1141b4b4ad65ed39d21e7a2c34c673`

Restoring the file reproduced the original hash exactly. This is the avalanche effect, and it is why hashes are used for integrity checking.

## Concepts (CompTIA Security+ Domain 1)
- Hashing is one-way, keyless, and deterministic — integrity, not confidentiality
- Hexadecimal is a representation of the output, not the hashing math itself
