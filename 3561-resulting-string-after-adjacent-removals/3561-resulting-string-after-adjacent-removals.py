class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for char in s :
            if len(stack) == 0 :
                stack.append(char)
            else :
                char_num1 = ord(stack[-1]) - 96
                char_num2 = ord(char) - 96
                char_num1, char_num2 = min(char_num1, char_num2), max(char_num1, char_num2)
                if char_num2 - char_num1 == 1 or (char_num1 == 1 and char_num2 == 26) :
                    stack.pop()
                else :
                    stack.append(char)

        ans = "".join(stack)
        return ans 

        