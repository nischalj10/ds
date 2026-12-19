class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # operators = {
        #     '+' : +
        #     '-' : -
        #     '*' : *
        #     '/' : /
        # }
        operators = ('+', '-', '*', '/')

        prev_value = None

        for i, token in enumerate(tokens):
            
            if i == 2 :
                element = int(tokens[i-2])
            else:
                element = prev_value
            
            # print(f"i = {i}, element = {element}, token = {token}")

            if token in operators:
                if token == '+':
                    prev_value = int(tokens[i-1]) + element
                    continue
                if token == '-':
                    prev_value = int(tokens[i-1]) - element
                    continue
                if token == '*':
                    prev_value = int(tokens[i-1]) * element
                    continue
                if token == '/':
                    prev_value = int(tokens[i-1]) / element
                    continue
        
        return prev_value


        