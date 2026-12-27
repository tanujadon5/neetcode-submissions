class Solution:
    def isValid(self, s: str) -> bool:

        st = []

        cltoop = { ')' :'(', '}' : '{', ']':'[' }

        for i in s:

            if i in cltoop :

                if st and st[-1] == cltoop[i]:
                    st.pop()

                else:
                    return False

            else:

                st.append(i)


        return True if not st else False
        