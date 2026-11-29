class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # tokens = ["1","2","+","3","*","4","-"]
        stack = []
        for token in tokens:
            if token.isdigit() or (token[0] == '-' and token[1:].isdigit()): #数字だった場合
                stack.append(int(token))
            else:
                a = stack.pop()
                b = stack.pop()
                if token == '+':
                    stack.append(b + a)
                elif token == '-':
                    stack.append(b - a)
                elif token == '*':
                    stack.append(b * a)
                else:
                    stack.append(int(b / a))
        return int(stack.pop())
