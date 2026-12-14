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
        counts = defaultdict(int)
        for c in t:
            counts[c] += 1
        
        matches = 0
        l = r = 0
        n = len(s)
        min_length = math.inf
        start = 0
        while l <= r < n:
            if r < n and s[r] in counts:
                counts[s[r]] -= 1
                if counts[s[r]] == 0:
                    matches += 1
            r += 1
            while matches == len(counts) and l <= r:
                length = r - l
                if length < min_length:
                    min_length = length
                    start = l
                if s[l] in counts:
                    counts[s[l]] += 1
                    if counts[s[l]] > 0:
                        matches -= 1
                l += 1
        return "" if min_length == math.inf else s[start:start + min_length]
            
