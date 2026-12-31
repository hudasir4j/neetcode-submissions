class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        for ch in tokens:
            if ch == "+" or ch =="*" or ch =="-" or ch == "/":
                num1 = st.pop()
                num2 = st.pop()
                if ch == "+":
                    st.append(int(num1) + int(num2))
                if ch == "-":
                    st.append(int(num2) - int(num1))
                if ch == "*":
                    st.append(int(num1) * int(num2))
                if ch == "/":

                    st.append(int(float(num2) / int(num1)))
            else:
                st.append(int(ch))
        return st[0]