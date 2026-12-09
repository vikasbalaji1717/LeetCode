
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # Store allowed replacements
        graph = {}

        for old, new in mappings:
            if old not in graph:
                graph[old] = set()
            graph[old].add(new)

        m = len(sub)
        n = len(s)

        # Check every possible substring of length m
        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if s[i + j] == sub[j]:
                    continue

                if s[i + j] not in graph.get(sub[j], set()):
                    match = False
                    break

            if match:
                return True

        return False
