class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        m = len(matrix)
        n = len(matrix[0])
        elements = []
        rs = 0
        re = m-1
        cs = 0
        ce = n-1
        while cs<=ce and rs<=re:
            j=cs
            while j<=ce:
                elements.append(matrix[rs][j])
                j+=1
            rs+=1
            i=rs
            while i<=re:
                elements.append(matrix[i][ce])
                i+=1
            ce-=1
            if rs>re:
                break
            k = ce
            while k>=cs:
                elements.append(matrix[re][k])
                k-=1
            re-=1
            if cs>ce:
                break
            l = re
            while l>=rs:
                elements.append(matrix[l][cs])
                l-=1
            cs+=1
        return elements
            