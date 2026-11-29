
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        parent = list(range(n))
        size = [1] * n

        # Find the representative of a group
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        # Merge two groups
        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x == root_y:
                return

            # Union by size
            if size[root_x] < size[root_y]:
                root_x, root_y = root_y, root_x

            parent[root_y] = root_x
            size[root_x] += size[root_y]

        result = []

        # Process each friend request
        for u, v in requests:

            root_u = find(u)
            root_v = find(v)

            # Already in the same group
            if root_u == root_v:
                result.append(True)
                continue

            can_accept = True

            # Check every restriction
            for x, y in restrictions:

                root_x = find(x)
                root_y = find(y)

                if ((root_x == root_u and root_y == root_v) or
                    (root_x == root_v and root_y == root_u)):

                    can_accept = False
                    break

            if can_accept:
                union(root_u, root_v)
                result.append(True)
            else:
                result.append(False)

        return result
