"""Hamming (7,4) error detection and correction (v2).

Bit positions (1-indexed):
    1: p1  (parity for positions 1, 3, 5, 7)
    2: p2  (parity for positions 2, 3, 6, 7)
    3: d1  (data bit 1)
    4: p4  (parity for positions 4, 5, 6, 7)
    5: d2  (data bit 2)
    6: d3  (data bit 3)
    7: d4  (data bit 4)

Even parity is used so each parity group contains an even number of 1s.
"""


def _validate_bits(bits: str, expected_length: int, name: str) -> None:
    """Validate that a bit string has the expected length and only '0'/'1'."""
    if not isinstance(bits, str):
        raise ValueError(
            f"{name} must be a {expected_length}-character string containing only '0' and '1'."
        )
    if len(bits) != expected_length:
        raise ValueError(
            f"{name} must be exactly {expected_length} bits long (got {len(bits)})."
        )
    if not set(bits).issubset({"0", "1"}):
        raise ValueError(
            f"{name} must contain only '0' and '1' (got {bits!r})."
        )


def encode(data_bits: str) -> str:
    """Encode a 4-bit data string into a 7-bit Hamming codeword (even parity).

    Args:
        data_bits: A 4-character string containing only '0' and '1' (e.g., "1011").

    Returns:
        A 7-character Hamming (7,4) codeword string ordered as [p1, p2, d1, p4, d2, d3, d4].
    """
    _validate_bits(data_bits, 4, "data_bits")

    d1, d2, d3, d4 = (int(bit) for bit in data_bits)

    # Calculate even parity bits for each overlapping group
    p1 = d1 ^ d2 ^ d4  # covers positions 1, 3, 5, 7
    p2 = d1 ^ d3 ^ d4  # covers positions 2, 3, 6, 7
    p4 = d2 ^ d3 ^ d4  # covers positions 4, 5, 6, 7

    return f"{p1}{p2}{d1}{p4}{d2}{d3}{d4}"


def decode(codeword: str) -> tuple[str, int]:
    """Decode a 7-bit Hamming codeword, correcting a single-bit error if present.

    Args:
        codeword: A 7-character string containing only '0' and '1'.

    Returns:
        A tuple of (data_bits, error_pos), where:
            - data_bits is the recovered 4-bit data string.
            - error_pos is the 1-indexed position of the flipped bit (0 if no error).
    """
    _validate_bits(codeword, 7, "codeword")

    bits = [int(bit) for bit in codeword]

    # Compute syndrome bits (each checks even parity for its group)
    s1 = bits[0] ^ bits[2] ^ bits[4] ^ bits[6]  # positions 1, 3, 5, 7
    s2 = bits[1] ^ bits[2] ^ bits[5] ^ bits[6]  # positions 2, 3, 6, 7
    s4 = bits[3] ^ bits[4] ^ bits[5] ^ bits[6]  # positions 4, 5, 6, 7

    # Combine syndrome bits as a binary number to locate the erroneous bit (1-7)
    error_pos = s4 * 4 + s2 * 2 + s1

    # Flip the erroneous bit if an error was detected
    if error_pos != 0:
        bits[error_pos - 1] ^= 1

    # Extract original data bits from positions 3, 5, 6, 7 (0-indexed: 2, 4, 5, 6)
    data_bits = f"{bits[2]}{bits[4]}{bits[5]}{bits[6]}"
    return data_bits, error_pos


def flip_bit(codeword: str, pos: int) -> str:
    """Flip the bit at 1-based position pos (1..7) in a 7-bit codeword.

    Args:
        codeword: A 7-character string containing only '0' and '1'.
        pos: 1-based bit position to flip (must be an integer from 1 to 7).

    Returns:
        The modified 7-character codeword with the bit at pos flipped.
    """
    _validate_bits(codeword, 7, "codeword")
    if isinstance(pos, bool) or not isinstance(pos, int) or not (1 <= pos <= 7):
        raise ValueError(f"pos must be an integer between 1 and 7 (got {pos!r}).")

    bits = list(codeword)
    bits[pos - 1] = "1" if bits[pos - 1] == "0" else "0"
    return "".join(bits)


def main() -> None:
    """Run an interactive CLI menu for Hamming (7,4) operations."""
    menu = (
        "\nHamming (7,4) Menu (v2)\n"
        "1. Encode 4 bits\n"
        "2. Decode 7 bits\n"
        "3. Simulate a single-bit error and recover it\n"
        "4. Exit\n"
    )

    while True:
        print(menu)
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            data_bits = input("Enter 4 data bits: ").strip()
            try:
                codeword = encode(data_bits)
            except ValueError as err:
                print(f"Error: {err}")
            else:
                print(f"Encoded codeword: {codeword}")

        elif choice == "2":
            codeword = input("Enter 7 codeword bits: ").strip()
            try:
                data_bits, error_pos = decode(codeword)
            except ValueError as err:
                print(f"Error: {err}")
            else:
                if error_pos == 0:
                    print(f"Decoded data: {data_bits} (no error detected)")
                else:
                    print(
                        f"Decoded data: {data_bits} "
                        f"(corrected error at position {error_pos})"
                    )

        elif choice == "3":
            data_bits = input("Enter 4 data bits: ").strip()
            try:
                codeword = encode(data_bits)
                raw_pos = input("Enter bit position to flip (1-7): ").strip()
                try:
                    pos = int(raw_pos)
                except ValueError as err:
                    raise ValueError(
                        f"pos must be an integer between 1 and 7 (got {raw_pos!r})."
                    ) from err
                corrupted = flip_bit(codeword, pos)
                recovered, error_pos = decode(corrupted)
            except ValueError as err:
                print(f"Error: {err}")
            else:
                print(f"Original data : {data_bits}")
                print(f"Encoded word  : {codeword}")
                print(f"Corrupted word: {corrupted} (flipped bit at position {pos})")
                print(f"Recovered data: {recovered} (detected error at position {error_pos})")

        elif choice == "4":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
