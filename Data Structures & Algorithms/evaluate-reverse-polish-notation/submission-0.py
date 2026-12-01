class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        myStack = []
        for tok in tokens:
            if tok in "+-*/":
                b = myStack.pop()
                a = myStack.pop()
                match tok:
                    case "+": myStack.append(a + b)
                    case "-": myStack.append(a - b)
                    case "*": myStack.append(a * b)
                    case "/": myStack.append(int(a/b))
            else:
                myStack.append(int(tok))
        return myStack[0]