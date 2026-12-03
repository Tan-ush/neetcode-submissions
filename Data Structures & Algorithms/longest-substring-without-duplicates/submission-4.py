class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        longest = 0
        front = 0
        end = 0
        while end != len(s):
            if s[end] in seen:
                new = seen[s[end]] + 1
                while front != new:
                    del seen[s[front]]
                    front += 1

            seen[s[end]] = end

            longest = max(longest, end - front + 1)
            end += 1
        return longest



        


        