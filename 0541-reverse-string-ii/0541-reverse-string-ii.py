class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        if len(s)<k:
            return s[::-1]

        # arr=[i for i in s]
        arr=list(s)
        
        

        start=0
        

        while start<len(s):
            l=start
            r=min(start+k-1,len(s)-1)

            while l<r:
                arr[l],arr[r]=arr[r],arr[l]
                l+=1
                r-=1
            start+=2*k
            
            
        return "".join(arr)
            

            

