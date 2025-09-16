class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        rows = [""] * numRows
        current_row = 0
        going_down = False

        for c in s:
            rows[current_row] += c
            # check if we are at the turning points
            if current_row == 0 or current_row == numRows - 1:
                going_down = not going_down

            # Move to the next row
            if going_down:
                current_row += 1
            else:
                current_row -= 1

        return "".join(rows)
        # that's a cool trick! it does the same as traversal concatenation in string!
