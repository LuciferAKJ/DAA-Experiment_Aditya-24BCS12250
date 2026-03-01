class ListNode:
    def __init__(self,val=0):
        self.val =val
        self.next = None
def detectCycle(head):
    visited = []
    current = head
    while current:
        if current in visited:
            return visited.index(current)
        visited.append(current)
        current =current.next
    return -1
def main():
    n = int(input())
    value = list(map(int,input().split()))
    pos = int(input())
    nodes = [ListNode(v)for v in value]
    for i in range(n - 1):
        nodes[i].next =nodes[i+1]
    if pos != -1:
        nodes[n-1].next = nodes[pos]
    result = detectCycle(nodes[0])
    if result != -1:
        print(f"tail connects to node index{result}")
    else:
        print("no cycle")
main()