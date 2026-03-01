def Finish(workload,D,capacity):
    days_need = 1
    work_done = 0
    for work in workload:
        if work_done+work>capacity:
            days_need += 1
            work_done_today = 0
        work_done_today += work
    return days_need<= D
def MinCapacity(workload,D):
    low = max(workload)
    high = sum(workload)
    answer = high
    while low <= high:
        mid = (low+high)//2
        if Finish(workload,D,mid):
            answer = mid
            high = mid-1
        else:
            low = mid+1
    return answer
def main():
    n = int(input())
    D = int(input())
    workload = list(map(int,input().split()))
    print(MinCapacity(workload,D))
main()