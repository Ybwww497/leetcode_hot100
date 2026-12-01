class Solution:
    def findAnagrams(self, s:str, p:str) -> list[int]:
        res = []
        m = len(p)
        # 字母异位词包含相同的字符及出现次数，因此排序后相同。
        target = sorted(p)      # 以s = "eat" 举例，sorted(s)会把s排序成一个列表['a','e','t'](注意不是字符串)

        # 枚举长度为 m 的子串，最后一个起点是 len(s) - m。
        for i in range(len(s) - m + 1):
            if sorted(s[i:i + m]) == target:
                res.append(i)

        return res

solution = Solution()
s = "cbaebabacd"
p = "abc"
res = solution.findAnagrams(s, p)
print("res =", res)