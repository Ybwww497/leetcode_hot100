# 注意这道题的滑动窗口长度是动态变化的
# 区分子串和子序列，子串必须连续，子序列不必连续，但必须保持原有的相对顺序
class Solution:
    def length0fLongestSubstring(self, s:str) -> int:
        seen = set()    # 集合，保存窗口内的字符，用于快速查重
        left = 0        # 当前窗口的左边界
        max_length = 0  # 记录历史最长合法窗口的长度

        for right in range(len(s)):    # right:当前窗口的右边界

            while s[right] in seen:    # 这里必须使用while而不是if，发现重复字符时，左指针指向的字符不一定就是重复字符。因此，只移动一次左指针不一定能够消除重复。
                seen.remove(s[left])
                left += 1

            seen.add(s[right])

            max_length = max(max_length, right - left + 1)

        return max_length

solution = Solution()
s = "abcabcbb"
max_length = solution.length0fLongestSubstring(s)
print("max_length =", max_length)