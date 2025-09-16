class Solution:
    def convert(self, s: str, numRows: int) -> str:
    # convert string to matrix
    # without the spaces if possible
    # if needed, remove empty lists

    # traverse the matrix
    # ALGO:
    # until there are no characters left in every list,
    # take the first character of each list sequentially. and apply the following : 
        # "[character]" : add to the string res
        # " " : don't add to the string
    # pop the character from the list and go to next sublist
        letters = s.strip().split("\n")
        j = 0 # sublist index
        res = ""
        nbRowsRemaining = numRows
        while nbRowsRemaining > 0:
            for i in range(nbRowsRemaining):
                if j < len(letters[i]):
                    if letters[i][j] != " ":
                        res += letters[i][j]
                else:
                    nbRowsRemaining -= 1
            j += 1 
            # when newline encountered, enters for loop again 
        print(letters)
        print(res)

test1 = """
P   A   H   N
A P L S I I G
Y   I   R
"""

test2 = " "

test3 = "A"
numRows = 3
s = Solution()
print(s.convert(test1, numRows))
print(s.convert(test2, 1 ))
print(s.convert(test3, 1))


