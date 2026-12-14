"""13. Roman To Integer

Link: https://leetcode.com/problems/roman-to-integer/
Topic: math-geometry
Difficulty: Easy

Approach
--------
Step 1: map every symbol to its value.
Step 2: walk the string left to right and compare each symbol with the NEXT one.

    - if current value < next value  -> subtractive pair (IV, IX, XL, XC, CD, CM)
      so this symbol is SUBTRACTED (the I in IV contributes -1)
    - otherwise                      -> it is ADDED

The last symbol has no next, so it is always added.

Example "MCMXCIV":
    M  (1000) >= C  -> +1000
    C  (100)  <  M  -> -100
    M  (1000) >= X  -> +1000
    X  (10)   <  C  -> -10
    C  (100)  >= I  -> +100
    I  (1)    <  V  -> -1
    V  (5)    last  -> +5
    total = 1994

Complexity
----------
Time:  O(n)  -- one pass over the string
Space: O(1)  -- the symbol table has a fixed 7 entries
"""


class Solution:
    def romanToInt(self, s: str) -> int:
        values = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000,
        }

        total = 0
        n = len(s)
        for i, symbol in enumerate(s):
            value = values[symbol]
            if i + 1 < n and value < values[s[i + 1]]:
                total -= value
            else:
                total += value
        return total


if __name__ == "__main__":
    tests = [
        (("III",), 3),
        (("LVIII",), 58),
        (("MCMXCIV",), 1994),
        (("IV",), 4),
        (("IX",), 9),
        (("XL",), 40),
        (("XC",), 90),
        (("CD",), 400),
        (("CM",), 900),
        (("MMMCMXCIX",), 3999),
    ]
    for args, expected in tests:
        got = Solution().romanToInt(*args)
        status = "ok  " if got == expected else "FAIL"
        print(f"{status} romanToInt{args!r} -> {got} (expected {expected})")
