# Naive Approach
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        first_pair = edges[0]

        u = first_pair[0]
        v = first_pair[1]

        is_u_not_center = False
        is_v_not_center = False

        for row in edges:
            if u not in row:
                is_u_not_center = True
            if v not in row:
                is_v_not_center = True

        if not is_u_not_center:
            return u
        else:
            return v

        