"""Unit tests for Hamming (7,4) encoding, decoding, and bit flipping."""

import unittest

from hamming import decode, encode, flip_bit


class TestHamming74(unittest.TestCase):
    """Exhaustive tests for all 16 4-bit messages and validation rules."""

    def test_all_16_inputs_no_error(self) -> None:
        for value in range(16):
            data = f"{value:04b}"
            with self.subTest(data=data):
                codeword = encode(data)
                self.assertEqual(len(codeword), 7)
                self.assertTrue(set(codeword).issubset({"0", "1"}))
                decoded, error_pos = decode(codeword)
                self.assertEqual(decoded, data)
                self.assertEqual(error_pos, 0)

    def test_all_16_inputs_all_single_bit_errors(self) -> None:
        for value in range(16):
            data = f"{value:04b}"
            codeword = encode(data)
            for pos in range(1, 8):
                with self.subTest(data=data, pos=pos):
                    corrupted = flip_bit(codeword, pos)
                    self.assertNotEqual(corrupted, codeword)
                    decoded, error_pos = decode(corrupted)
                    self.assertEqual(decoded, data)
                    self.assertEqual(error_pos, pos)

    def test_flip_bit_flips_only_target_position(self) -> None:
        codeword = "0101010"
        for pos in range(1, 8):
            with self.subTest(pos=pos):
                flipped = flip_bit(codeword, pos)
                diffs = [
                    i + 1
                    for i, (orig, new) in enumerate(zip(codeword, flipped))
                    if orig != new
                ]
                self.assertEqual(diffs, [pos])

    def test_encode_invalid_inputs(self) -> None:
        invalid_inputs = [
            "",
            "101",
            "10110",
            "1021",
            "abcd",
            "10 1",
            1011,
            None,
            ["1", "0", "1", "1"],
        ]
        for bad in invalid_inputs:
            with self.subTest(data_bits=bad):
                with self.assertRaises(ValueError):
                    encode(bad)  # type: ignore[arg-type]

    def test_decode_invalid_inputs(self) -> None:
        invalid_inputs = [
            "",
            "101010",
            "10101010",
            "1010102",
            "abcdefg",
            "101 101",
            1010101,
            None,
            ["0"] * 7,
        ]
        for bad in invalid_inputs:
            with self.subTest(codeword=bad):
                with self.assertRaises(ValueError):
                    decode(bad)  # type: ignore[arg-type]

    def test_flip_bit_invalid_inputs(self) -> None:
        for bad_word in ["", "101", "1010102", 1010101, None]:
            with self.subTest(codeword=bad_word):
                with self.assertRaises(ValueError):
                    flip_bit(bad_word, 1)  # type: ignore[arg-type]

        for bad_pos in [0, 8, -1, 1.5, "3", True, False, None]:
            with self.subTest(pos=bad_pos):
                with self.assertRaises(ValueError):
                    flip_bit("0000000", bad_pos)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
