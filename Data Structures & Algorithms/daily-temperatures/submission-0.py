class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        i = 0
        j = i+1
        n = len(temperatures)

        while(i < n):

            while(j < n):
                print('1',i,j)
                if(temperatures[j] > temperatures[i]):
                    print('2',i,j)
                    temperatures[i] = j-i
                    i += 1
                    j = i+1
                else:
                    j += 1

            temperatures[i] = 0
            i += 1
            j = i+1

        temperatures[n-1] = 0

        return temperatures
        