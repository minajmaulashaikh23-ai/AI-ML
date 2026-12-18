#1. Second-largest unique element (without sort/max)

arr = [10, 20, 40, 30, 40]

largest = second = float('-inf')

for x in arr:
    if x > largest:
        second = largest
        largest = x
    elif largest > x > second:
        second = x

print(second if second != float('-inf') else None)

#2. Find all pairs whose sum equals target

arr = [2, 4, 3, 5, 7, 8]
target = 10

seen = set()
pairs = set()

for x in arr:
    y = target - x
    if y in seen:
        pairs.add((min(x, y), max(x, y)))
    seen.add(x)

print(list(pairs))

#3. Move all zeros to the end

arr = [0, 1, 0, 3, 12]

result = [x for x in arr if x != 0]
result += [0] * (len(arr) - len(result))

print(result)

#4. Find missing number from 1 to N

arr = [1, 2, 4, 5]
n = 5

missing = n * (n + 1) // 2 - sum(arr)

print(missing)

#5. Find duplicate elements without nested loops

arr = [1, 2, 3, 2, 4, 3, 5]

seen = set()
duplicates = set()

for x in arr:
    if x in seen:
        duplicates.add(x)
    seen.add(x)

print(list(duplicates))

#6. First non-repeating character

s = "aabbcde"

for ch in s:
    if s.count(ch) == 1:
        print(ch)
        break

#7. Check whether two strings are anagrams without sorted()

s1 = "listen"
s2 = "silent"

if len(s1) != len(s2):
    print("Not Anagram")
else:
    count = {}

    for ch in s1:
        count[ch] = count.get(ch, 0) + 1

    for ch in s2:
        count[ch] = count.get(ch, 0) - 1

    if all(v == 0 for v in count.values()):
        print("Anagram")
    else:
        print("Not Anagram")

#8. Merge two sorted arrays without sort()

a = [1, 3, 5]
b = [2, 4, 6]

i = j = 0
result = []

while i < len(a) and j < len(b):
    if a[i] < b[j]:
        result.append(a[i])
        i += 1
    else:
        result.append(b[j])
        j += 1

result.extend(a[i:])
result.extend(b[j:])

print(result)

#9. Rotate array right by K positions

arr = [1, 2, 3, 4, 5]
k = 2

k = k % len(arr)

result = arr[-k:] + arr[:-k]

print(result)

#10. Intersection including duplicate occurrences

a = [1, 2, 2, 3, 4]
b = [2, 2, 3, 5]

count = {}
result = []

for x in a:
    count[x] = count.get(x, 0) + 1

for x in b:
    if count.get(x, 0) > 0:
        result.append(x)
        count[x] -= 1

print(result)

#11. Maximum sum of contiguous subarray (Kadane's Algorithm)

arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

current = maximum = arr[0]

for x in arr[1:]:
    current = max(x, current + x)
    maximum = max(maximum, current)

print(maximum)

#12. Longest substring without repeating characters

s = "abcabcbb"

seen = {}
left = 0
maximum = 0

for right in range(len(s)):
    ch = s[right]

    if ch in seen and seen[ch] >= left:
        left = seen[ch] + 1

    seen[ch] = right
    maximum = max(maximum, right - left + 1)

print(maximum)

#13. Longest common prefix

words = ["flower", "flow", "flight"]

prefix = words[0]

for word in words[1:]:
    while not word.startswith(prefix):
        prefix = prefix[:-1]

print(prefix)

#14. Group strings into anagram groups

words = ["eat", "tea", "tan", "ate", "nat", "bat"]

groups = {}

for word in words:
    key = tuple(sorted(word))
    groups.setdefault(key, []).append(word)

print(list(groups.values()))

#15. Kth largest element

arr = [3, 2, 1, 5, 6, 4]
k = 2

unique = set(arr)
largest = []

while unique and len(largest) < k:
    current = max(unique)
    largest.append(current)
    unique.remove(current)

print(largest[-1] if len(largest) == k else None)

#16. Balanced parentheses using stack

s = "{[()]}"

stack = []
pairs = {')': '(', '}': '{', ']': '['}

for ch in s:
    if ch in "({[":
        stack.append(ch)
    elif ch in ")}]":
        if not stack or stack.pop() != pairs[ch]:
            print("Not Balanced")
            break
else:
    print("Balanced" if not stack else "Not Balanced")


#17. Find all subarrays whose sum equals target

arr = [1, 2, 3, 2, 1]
target = 5

for i in range(len(arr)):
    total = 0

    for j in range(i, len(arr)):
        total += arr[j]

        if total == target:
            print(arr[i:j+1])


#18. Merge overlapping intervals

intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]

intervals.sort()
result = []

for start, end in intervals:
    if result and start <= result[-1][1]:
        result[-1][1] = max(result[-1][1], end)
    else:
        result.append([start, end])

print(result)

#19. Search in rotated sorted array

arr = [4, 5, 6, 7, 0, 1, 2]
target = 0

left, right = 0, len(arr) - 1
answer = -1

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == target:
        answer = mid
        break

    if arr[left] <= arr[mid]:
        if arr[left] <= target < arr[mid]:
            right = mid - 1
        else:
            left = mid + 1
    else:
        if arr[mid] < target <= arr[right]:
            left = mid + 1
        else:
            right = mid - 1

print(answer)

#20. Longest consecutive sequence

arr = [100, 4, 200, 1, 3, 2]

nums = set(arr)
longest = 0

for x in nums:
    if x - 1 not in nums:
        current = x
        length = 1

        while current + 1 in nums:
            current += 1
            length += 1

        longest = max(longest, length)

print(longest)

#21. Trapping rainwater

height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]

left = 0
right = len(height) - 1

left_max = right_max = 0
water = 0

while left < right:
    if height[left] < height[right]:
        left_max = max(left_max, height[left])
        water += left_max - height[left]
        left += 1
    else:
        right_max = max(right_max, height[right])
        water += right_max - height[right]
        right -= 1

print(water)

#22. Median of two sorted arrays – O(log(min(m,n)))


def findMedian(a, b):
    if len(a) > len(b):
        a, b = b, a

    m, n = len(a), len(b)
    low, high = 0, m

    while low <= high:
        i = (low + high) // 2
        j = (m + n + 1) // 2 - i

        l1 = float('-inf') if i == 0 else a[i-1]
        r1 = float('inf') if i == m else a[i]

        l2 = float('-inf') if j == 0 else b[j-1]
        r2 = float('inf') if j == n else b[j]

        if l1 <= r2 and l2 <= r1:
            if (m + n) % 2:
                return max(l1, l2)
            return (max(l1, l2) + min(r1, r2)) / 2

        elif l1 > r2:
            high = i - 1
        else:
            low = i + 1

a = [1, 3]
b = [2]

print(findMedian(a, b))

#23. Maximum product subarray

arr = [2, 3, -2, 4]

maximum = minimum = result = arr[0]

for x in arr[1:]:
    if x < 0:
        maximum, minimum = minimum, maximum

    maximum = max(x, maximum * x)
    minimum = min(x, minimum * x)

    result = max(result, maximum)

print(result)

#24. Smallest missing positive integer

arr = [3, 4, -1, 1]

nums = set(arr)
answer = 1

while answer in nums:
    answer += 1

print(answer)

#25. Count subarrays whose sum equals K

arr = [1, 2, 3]
k = 3

count = {0: 1}
total = answer = 0

for x in arr:
    total += x

    answer += count.get(total - k, 0)
    count[total] = count.get(total, 0) + 1

print(answer)

#26. Longest increasing subsequence

arr = [10, 9, 2, 5, 3, 7, 101, 18]

dp = []

for x in arr:
    if not dp or x > dp[-1]:
        dp.append(x)
    else:
        left, right = 0, len(dp) - 1

        while left < right:
            mid = (left + right) // 2

            if dp[mid] < x:
                left = mid + 1
            else:
                right = mid

        dp[left] = x

print(len(dp))

#27. Coin Change using Dynamic Programming

coins = [1, 2, 5]
amount = 11

dp = [float('inf')] * (amount + 1)
dp[0] = 0

for coin in coins:
    for i in range(coin, amount + 1):
        dp[i] = min(dp[i], dp[i - coin] + 1)

print(dp[amount] if dp[amount] != float('inf') else -1)

#28. Word Break using Dynamic Programming

s = "leetcode"
words = {"leet", "code"}

dp = [False] * (len(s) + 1)
dp[0] = True

for i in range(1, len(s) + 1):
    for j in range(i):
        if dp[j] and s[j:i] in words:
            dp[i] = True
            break

print(dp[-1])

#29. Minimum jumps to reach last index

arr = [2, 3, 1, 1, 4]

jumps = 0
current_end = 0
farthest = 0

for i in range(len(arr) - 1):
    farthest = max(farthest, i + arr[i])

    if i == current_end:
        if farthest == current_end:
            jumps = -1
            break

        jumps += 1
        current_end = farthest

print(0 if len(arr) <= 1 else jumps)

#30. Stock maximum profit with multiple transactions

prices = [7, 1, 5, 3, 6, 4]

profit = 0

for i in range(1, len(prices)):
    if prices[i] > prices[i-1]:
        profit += prices[i] - prices[i-1]

print(profit)

#31. LRU Cache – O(1)

from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1

        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value

        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


cache = LRUCache(2)
cache.put(1, 10)
cache.put(2, 20)
print(cache.get(1))
cache.put(3, 30)
print(cache.get(2))

#31. LRU Cache – O(1)

from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1

        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value

        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


cache = LRUCache(2)
cache.put(1, 10)
cache.put(2, 20)
print(cache.get(1))
cache.put(3, 30)
print(cache.get(2))

#32. Min Stack – O(1)

class MinStack:
    def __init__(self):
        self.stack = []
        self.minimum = []

    def push(self, x):
        self.stack.append(x)

        if not self.minimum or x <= self.minimum[-1]:
            self.minimum.append(x)

    def pop(self):
        if not self.stack:
            return None

        x = self.stack.pop()

        if x == self.minimum[-1]:
            self.minimum.pop()

        return x

    def top(self):
        return self.stack[-1] if self.stack else None

    def getMin(self):
        return self.minimum[-1] if self.minimum else None


s = MinStack()
s.push(5)
s.push(2)
s.push(8)

print(s.getMin())

#33. Number of islands using DFS

grid = [
    ["1", "1", "0", "0"],
    ["1", "0", "0", "1"],
    ["0", "0", "1", "1"]
]

rows = len(grid)
cols = len(grid[0])

def dfs(i, j):
    if i < 0 or j < 0 or i >= rows or j >= cols:
        return

    if grid[i][j] != "1":
        return

    grid[i][j] = "0"

    dfs(i+1, j)
    dfs(i-1, j)
    dfs(i, j+1)
    dfs(i, j-1)

islands = 0

for i in range(rows):
    for j in range(cols):
        if grid[i][j] == "1":
            islands += 1
            dfs(i, j)

print(islands)

#34. Dijkstra's shortest path algorithm

import heapq

graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: []
}

def dijkstra(graph, start):
    dist = {node: float('inf') for node in graph}
    dist[start] = 0

    pq = [(0, start)]

    while pq:
        d, node = heapq.heappop(pq)

        if d > dist[node]:
            continue

        for neighbour, weight in graph[node]:
            new_dist = d + weight

            if new_dist < dist[neighbour]:
                dist[neighbour] = new_dist
                heapq.heappush(pq, (new_dist, neighbour))

    return dist

print(dijkstra(graph, 0))

#35. Detect cycle in directed and undirected graph

# Directed graph

def directed_cycle(graph):
    visited = set()
    path = set()

    def dfs(node):
        visited.add(node)
        path.add(node)

        for neighbour in graph[node]:
            if neighbour not in visited:
                if dfs(neighbour):
                    return True
            elif neighbour in path:
                return True

        path.remove(node)
        return False

    for node in graph:
        if node not in visited:
            if dfs(node):
                return True

    return False


graph = {
    0: [1],
    1: [2],
    2: [0]
}

print(directed_cycle(graph))

#36. Topological sorting

from collections import deque

graph = {
    0: [1, 2],
    1: [3],
    2: [3],
    3: []
}

indegree = {node: 0 for node in graph}

for node in graph:
    for neighbour in graph[node]:
        indegree[neighbour] += 1

queue = deque([node for node in graph if indegree[node] == 0])
result = []

while queue:
    node = queue.popleft()
    result.append(node)

    for neighbour in graph[node]:
        indegree[neighbour] -= 1

        if indegree[neighbour] == 0:
            queue.append(neighbour)

print(result if len(result) == len(graph) else "Cycle exists")

#37. N-Queens problem

def solve_n_queens(n):
    board = [["."] * n for _ in range(n)]
    result = []

    cols = set()
    diag1 = set()
    diag2 = set()

    def backtrack(row):
        if row == n:
            result.append(["".join(r) for r in board])
            return

        for col in range(n):
            if col in cols or row-col in diag1 or row+col in diag2:
                continue

            board[row][col] = "Q"
            cols.add(col)
            diag1.add(row-col)
            diag2.add(row+col)

            backtrack(row+1)

            board[row][col] = "."
            cols.remove(col)
            diag1.remove(row-col)
            diag2.remove(row+col)

    backtrack(0)
    return result


print(solve_n_queens(4))

#38. Generate permutations without duplicates

def permutations(arr):
    result = []

    def backtrack(path, remaining):
        if not remaining:
            result.append(path[:])
            return

        used = set()

        for i in range(len(remaining)):
            if remaining[i] in used:
                continue

            used.add(remaining[i])

            backtrack(
                path + [remaining[i]],
                remaining[:i] + remaining[i+1:]
            )

    backtrack([], arr)
    return result


print(permutations([1, 1, 2]))

#39. Serialize and deserialize binary tree

class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def serialize(root):
    if not root:
        return "None"

    return (
        str(root.val) + "," +
        serialize(root.left) + "," +
        serialize(root.right)
    )


def deserialize(data):
    values = iter(data.split(","))

    def build():
        val = next(values)

        if val == "None":
            return None

        node = Node(int(val))
        node.left = build()
        node.right = build()

        return node

    return build()


root = Node(1)
root.left = Node(2)
root.right = Node(3)

data = serialize(root)
print(data)

new_root = deserialize(data)
print(new_root.val)

#40. Lowest Common Ancestor in Binary Tree

class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def lowest_common_ancestor(root, p, q):
    if root is None or root == p or root == q:
        return root

    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    if left and right:
        return root

    return left if left else right


root = Node(3)
root.left = Node(5)
root.right = Node(1)

root.left.left = Node(6)
root.left.right = Node(2)

ans = lowest_common_ancestor(root, root.left, root.right)

print(ans.val if ans else None)

