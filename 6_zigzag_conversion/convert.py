""" v1 : Functional
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        l = []
        i = 0
        l.append([])
        while numRows - i > 0:
            for c in s:
                if c == "\n":
                    i += 1
                    l.append([])
                else:
                    if c != " ":
                        l[i].append(c)
        print(l)
"""

class Solution:
    def convert(self, s: str, numRows: int) -> str:
         # convert string to list
        l = []
        i = 0
        l.append([]) 
        while numRows - i > 0:
            for c in s:
                if c == "\n":
                    i += 1
                    l.append([])
                else:
                   # if c != " ":
                    l[i].append(c)
        # clean up empty lists
        for l2 in l:
            if l2 == []:
                l.remove(l2)
        # count nb of letters to consume
        total = 0
        for j in range(numRows):
            total += len(l[j]) # final treatment res = "" remainingRows = numRows
        if remainingRows != len(l):
            print("error: l number of lines is wrong")
        i2 = 0
        while total > 0:
            for i1 in range(remainingRows):
                if len(l[i1]) - i2 > 0:
                    cur = l[i1][i2]
                    print("cur: " + cur)
                    if cur != " ":
                        res += cur
                    total -= 1
                else:
                    remainingRows -= 1
            i2 += 1
        return res
                


s = """
P   A   H   N
A P L S I I G
Y   I   R
"""
numRows = 3
ss = Solution()
print(ss.convert(s, numRows))
