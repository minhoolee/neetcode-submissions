class Solution:
    def longestPalindrome(self, s: str) -> str:
        # Expand out from center
        # T: O(n^2)
        # S: O(n) to keep track of max
        # Loop over each char in s
        # Check left char and right char are equal then keep going
        # Update max string after chars not equal and continue
        # Return max string
        # ababd
        # abaabd
        # l: 1
        # r: 4
        # max_len = 4
        # start = 1
        n = len(s)
        max_len = 0
        start = 0

        def expand(l, r):
            # Expand out if surrounding chars are palindrome
            while (0 <= l - 1 and r + 1 < n) and s[l - 1] == s[r + 1]:
                l -= 1
                r += 1
            return l, r

        for i in range(n):
            # Check odd length
            l, r = expand(i, i)

            new_len = r - l + 1
            if new_len > max_len:
                max_len = new_len
                start = l

            # Check even length
            if not (0 <= i and i + 1 < n) or s[i] != s[i + 1]:
                continue

            l, r = expand(i, i + 1)

            new_len = r - l + 1
            if new_len > max_len:
                max_len = new_len
                start = l
            
        return s[start: start + max_len]