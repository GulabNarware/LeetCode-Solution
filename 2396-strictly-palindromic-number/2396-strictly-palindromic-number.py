class Solution:
    def isStrictlyPalindromic(self, n: int) -> bool:

        def convert(num,base):
            digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            ans=""

            while num>0:
                ans = digits[num%base]+ans
                num//=base

            return ans

        base=2
        while base<=n-2:
            check=convert(n,base)
            if check!=check[::-1]:
                return False

            base+=1

        return True

