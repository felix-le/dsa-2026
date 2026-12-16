# Lesson page: https://felix-le.github.io/dsa-2026/dsa-dsa-oct-29-roman-to-integer.html
"""
# 13. Roman to Integer

Roman numerals are represented by seven different symbols: I, V, X, L, C, D and M.

| Symbol | Value |
|--------|-------|
| I      | 1     |
| V      | 5     |
| X      | 10    |
| L      | 50    |
| C      | 100   |
| D      | 500   |
| M      | 1000  |

For example, 2 is written as II in Roman numeral, just two ones added together. 

12 is written as XII, which is simply X + II. The number 27 is written as XXVII, which is XX + V + II.

Roman numerals are usually written largest to smallest from left to right. However, the numeral for four is not IIII. Instead, the number four is written as IV. Because the one is before the five we subtract it making four. The same principle applies to the number nine, which is written as IX. There are six instances where subtraction is used:

- I can be placed before V (5) and X (10) to make 4 and 9.
- X can be placed before L (50) and C (100) to make 40 and 90.
- C can be placed before D (500) and M (1000) to make 400 and 900.

Given a roman numeral, convert it to an integer.

**Example 1:**

Input: s = "III"
Output: 3
Explanation: III = 3.

**Example 2:**

Input: s = "LVIII"
Output: 58
Explanation: L = 50, V = 5, III = 3.

**Example 3:**

Input: s = "MCMXCIV"
Output: 1994
Explanation: M = 1000, CM = 900, XC = 90 and IV = 4.

**Constraints:**

- 1 <= s.length <= 15
- s contains only the characters ('I', 'V', 'X', 'L', 'C', 'D', 'M').
- It is guaranteed that s is a valid roman numeral in the range [1, 3999].
"""
class Solution:
    def romanToInt(self, s: str) -> int:
        values = {'I': 1, 'V': 5, 'X': 10, 'L': 50,
                  'C': 100, 'D': 500, 'M': 1000}

        total = 0
        i = 0

        while i < len(s):
            current = s[i]
            next_char = s[i + 1] if i + 1 < len(s) else None

            if current == 'I' and (next_char == 'V' or next_char == 'X'):
                total += 4 if next_char == 'V' else 9
                i += 2
            elif current == 'X' and (next_char == 'L' or next_char == 'C'):
                total += 40 if next_char == 'L' else 90
                i += 2
            elif current == 'C' and (next_char == 'D' or next_char == 'M'):
                total += 400 if next_char == 'D' else 900
                i += 2
            else:
                total += values[current]
                i += 1

        return total
