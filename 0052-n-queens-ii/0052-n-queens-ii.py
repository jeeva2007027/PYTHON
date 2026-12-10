class Solution(object):
    def totalNQueens(self, n):
        """
        :type n: int
        :rtype: int
        """
    
        def backtrack(row, cols, diag1, diag2):
            if row == n:
                self.count += 1
                return

            available = ((1 << n) - 1) & ~(cols | diag1 | diag2)

            while available:
                col_bit = available & -available
                available ^= col_bit
                backtrack(row + 1,
                          cols | col_bit,
                          (diag1 | col_bit) << 1,
                          (diag2 | col_bit) >> 1)

        self.count = 0
        backtrack(0, 0, 0, 0)
        return self.count
