"""<number>. <Title>

Link: https://leetcode.com/problems/<slug>/
Topic: <topic>
Difficulty: Easy | Medium | Hard

Approach
--------
<2-4 lines: the idea, and why it works.>

Complexity
----------
Time:  O(...)
Space: O(...)
"""


class Solution:
    def solve(self) -> None:
        ...


if __name__ == "__main__":
    tests = [
        # (args, expected),
    ]
    for args, expected in tests:
        got = Solution().solve(*args)
        status = "ok" if got == expected else "FAIL"
        print(f"{status}: solve({args!r}) -> {got!r} (expected {expected!r})")
