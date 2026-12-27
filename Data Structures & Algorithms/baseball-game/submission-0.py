class Solution:
    def calPoints(self, ops: List[str]) -> int:

        new = []
        res = 0

        for i in range(len(ops)):
    
            if ops[i] == "D":
                new.append(int(new[-1])*2)
            elif ops[i] == "+":
                new.append(int(new[-1]) + int(new[-2]))
            elif ops[i] == "C":
                new.pop()
            else:
                new.append(int(ops[i]))
            

        res = sum(new)

        return res



        