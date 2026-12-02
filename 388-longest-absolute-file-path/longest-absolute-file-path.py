
class Solution:
    def lengthLongestPath(self, input: str) -> int:

        stack = [-1]
        max_length = 0

        for line in input.split('\n'):

            depth = line.count('\t')
            name = line[depth:]

            # Remove directories that are no longer parents
            while len(stack) > depth + 1:
                stack.pop()

            # Calculate current absolute path length
            current_length = stack[-1] + 1 + len(name)

            # Check whether it is a file
            if '.' in name:
                max_length = max(max_length, current_length)
            else:
                stack.append(current_length)

        return max_length
