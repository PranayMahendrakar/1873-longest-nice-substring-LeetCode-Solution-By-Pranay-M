class Solution:
    def longestNiceSubstring(self, s: str) -> str:
        # Divide and conquer: split on bad chars
        # Time: O(n^2), Space: O(n)
        if len(s) < 2:
            return ""
        
        char_set = set(s)
        for i, c in enumerate(s):
            if c.swapcase() not in char_set:
                # Split at this position
                left = self.longestNiceSubstring(s[:i])
                right = self.longestNiceSubstring(s[i+1:])
                return left if len(left) >= len(right) else right
        
        return s  # Whole string is nice