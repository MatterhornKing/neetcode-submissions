class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0
        count = {}
        ans = 0
        while right < len(s):
            if s[right] not in count:
                count[s[right]] = 1
            else:
                count[s[right]] += 1
            
            maxFreq = max(count.values())
            if (right - left) + 1 - maxFreq <= k:
                if right - left + 1 > ans:
                    ans = right - left + 1
            else:
                count[s[left]] -= 1
                left += 1
            right += 1
        return ans