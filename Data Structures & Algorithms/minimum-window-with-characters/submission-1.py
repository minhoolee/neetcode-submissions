class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # Sliding window with matches dict
        # T: O(n + m)
        # S: O(m)
        # Tests:
        # Input: s = "OUZODYXAZV", t = "XYZ"
        # Output: "YXAZ"
        # counts: 
        # X: 0
        # Y: 1
        # Z: 0
        # 0123456789
        # OUZODYXAZV
        # s[l]: s[6]: X
        # s[r]: s[10]: V
        # matches: 2
        # min_length: 4
        # start: 5
        # res: YXAZ
        counts = Counter(t)
        
        need = len(counts)
        have = 0
        l = 0
        n = len(s)
        min_length = math.inf
        start = 0
        for r in range(n):
            if s[r] in counts:
                counts[s[r]] -= 1
                if counts[s[r]] == 0:
                    have += 1
            while have == need:
                length = r - l + 1
                if length < min_length:
                    min_length = length
                    start = l
                if s[l] in counts:
                    counts[s[l]] += 1
                    if counts[s[l]] > 0:
                        have -= 1
                l += 1
        return "" if min_length == math.inf else s[start:start + min_length]
            
