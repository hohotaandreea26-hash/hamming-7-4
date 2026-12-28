"""Hamming (7,4) error detection and correction (v1).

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
    if not isinstance(bits, str) or len(bits) != expected_length or not set(bits).issubset({"0", "1"}):
        raise ValueError(f"{name} must be a {expected_length}-character string of '0' and '1'.")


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


def main() -> None:
    """Demonstrate encoding, introducing a single-bit error, and decoding."""
    original_data = "1011"
    codeword = encode(original_data)
    print(f"Original data : {original_data}")
    print(f"Encoded word  : {codeword}")

    # Verify decoding without errors
    decoded_clean, err_clean = decode(codeword)
    print(f"Clean decode  : {decoded_clean} (error position: {err_clean})")

    # Introduce a single-bit error at 1-indexed position 5 (index 4)
    flip_pos = 5
    bits = list(codeword)
    bits[flip_pos - 1] = "1" if bits[flip_pos - 1] == "0" else "0"
    corrupted = "".join(bits)
    print(f"Corrupted word: {corrupted} (flipped bit at position {flip_pos})")

    # Decode and correct the corrupted codeword
    decoded_fixed, err_pos = decode(corrupted)
    print(f"Decoded data  : {decoded_fixed} (error position: {err_pos})")


if __name__ == "__main__":
    main()
