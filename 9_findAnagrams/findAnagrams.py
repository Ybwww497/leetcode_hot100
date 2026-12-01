# 不像暴力解法一样统计整个窗口的字符频次，而是只更新发生变化的前后两个字符，可以降低时间复杂度
class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        n = len(s)
        m = len(p)
        res = []

        if n < m:
            return res
        
        # 存储字符出现的次数，因为只包含小写字母，创建两个长度为26的数组
        p_count = [0] * 26
        s_count = [0] * 26

        # 1. 初始化目标字符串和第一个窗口的字符频次
        for i in range(m):
            p_count[ord(p[i]) - ord('a')] += 1   # 使用ord()函数获取单个字符对应的Unicode编码值，并通过与ord('a')相减将字母转换成数组下标
            s_count[ord(s[i]) - ord('a')] += 1

        # 2. 判断第一个窗口
        if p_count == s_count:
            res.append(0)

        # 3. 向右移动滑动窗口
        for right in range(m, n):

            # 移出窗口最左边的字符
            s_count[ord(s[right - m]) - ord('a')] -= 1

            # 加入窗口右边的新字符
            s_count[ord(s[right]) - ord('a')] += 1

            # 判断当前窗口是否满足条件
            if p_count == s_count:
                res.append(right - m + 1)

        return res

solution = Solution()
s = "cbaebabacd"
p = "abc"
res = solution.findAnagrams(s, p)
print("res =", res)