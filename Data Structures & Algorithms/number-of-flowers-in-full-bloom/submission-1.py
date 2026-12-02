class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:
        #flowers.sort(key = lambda x: x[0])
        flowers.sort()
        start = [x[0] for x in flowers]
        end = [x[1] for x in flowers]
        end.sort()

        ans = []

        def binarySearch(x, flo):
            left = 0
            right = len(flo)
            #print(left, right)
            while left < right:
                mid = (right + left) // 2
                if flo[mid] <= x:
                    left = mid + 1
                else:
                    right = mid
                #print(flo[mid], mid, left, right)
            #if x >= flo[-1]:
                #return (right + left) // 2 + 1
            # 从mid往前的数都是ok的 但如果》=最后一个值就有问题
            return (right + left) // 2

        def binarySearch2(x, flo):
            left = 0
            right = len(flo)
            #print(left, right)
            while left < right:
                mid = (right + left) // 2
                if flo[mid] < x:
                    left = mid + 1
                else:
                    right = mid
                #print(flo[mid], mid, left, right)
            #if x >= flo[-1]:
                #return (right + left) // 2 + 1
            # 从mid往前的数都是ok的 但如果》=最后一个值就有问题
            return (right + left) // 2

        for p in people:
            one = binarySearch(p, start)
            two = binarySearch2(p, end)
            
            ans.append(one-two)
        
        return ans
