class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        ps=[[p,i] for p,i in zip(position,speed)]
        ps.sort()
        fs=[(target-ps[i][0])/ps[i][1] for i in range(len(ps))]
        res=0
        t=0
        for i in range(len(fs)-1,-1,-1):
            if t<fs[i]:
                res+=1
                t=fs[i]
        return res