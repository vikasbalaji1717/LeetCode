class Solution:
    def deserialize(self, s: str) -> NestedInteger:

        # Case 1: Input is a single integer
        if s[0] != '[':
            return NestedInteger(int(s))

        stack = []
        num = ""

        for ch in s:

            if ch == '[':
                # Create a new nested list
                current = NestedInteger()

                # Add it to its parent list
                if stack:
                    stack[-1].add(current)

                stack.append(current)

            elif ch in "0123456789-":
                # Build the number
                num += ch

            elif ch == ',' or ch == ']':
                # If a number exists, add it
                if num:
                    stack[-1].add(NestedInteger(int(num)))
                    num = ""

                # Finish the current nested list
                if ch == ']' and len(stack) > 1:
                    stack.pop()

        return stack[0]