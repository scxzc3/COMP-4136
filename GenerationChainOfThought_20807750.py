# Q1(EASY):
"""
Step‑by‑step reasoning:
First, a palindrome reads the same forwards and backwards.
We need to ignore case differences, so convert input string to lower case.
Then compare lower‑cased string with its reversed version.
Do not modify original input string, so make a lower‑copy only.
Return boolean result of comparison.
"""
def L1(A1):
    lower_s = A1.lower()
    return lower_s == lower_s[::-1]
print(L1("abcba"), L1("Abc"), L1(""))  # Expected True; False; True

# Q2(EASY):
"""
Step‑by‑step reasoning:
Factorial of 0 is defined as 1.
Initialize result as 1.
Loop from 2 to n inclusive, multiply result by each integer.
Finally return computed factorial value.
Input n is non‑negative, no need for exception handling.
"""
def L2(A2):
    res = 1
    for i in range(2, A2 + 1):
        res *= i
    return res
print(L2(1), L2(6), L2(8))  # Expected 1; 720; 40320

# Q3(EASY):
"""
Step‑by‑step reasoning:
Prime number is a number greater than or equal to 2.
Numbers less than 2 are not prime, return False directly.
Check divisor from 2 up to square root of num.
If any divisor divides num with remainder zero → not prime.
If loop finishes with no divisors found → it is prime.
"""
def L3(A3):
    if A3 < 2:
        return False
    for i in range(2, int(A3 ** 0.5) + 1):
        if A3 % i == 0:
            return False
    return True
print(L3(2), L3(9), L3(97))  # Expected True; False; True

# Q4(EASY):
"""
Step‑by‑step reasoning:
We cannot use built‑in sum() function.
Initialize total to zero.
Iterate every number inside num_list, add each number to total.
After iteration completes, return total sum value.
"""
def L4(A4):
    total = 0
    for num in A4:
        total += num
    return total
print(L4([1, 2, 3]), L4([]), L4([-1, 5]))  # Expected 6; 0; 4

# Q5(EASY):
"""
Step‑by‑step reasoning:
Vowels are a,e,i,o,u, both upper and lower case.
Convert each character to lower case for checking.
Set counter equal zero at start.
Loop each character in input text; increment counter when character is vowel.
Return final counter integer.
"""
def L5(A5):
    vowels = {"a", "e", "i", "o", "u"}
    cnt = 0
    for ch in A5.lower():
        if ch in vowels:
            cnt += 1
    return cnt
print(L5("LOVE"), L5("banana"), L5("abcd"))  # Expected 2; 3; 1

# Q6(EASY):
"""
Step‑by‑step reasoning:
Cannot use s[::-1] slice shortcut.
Create empty result string.
Loop each character from original string, put each new character at front of result.
After loop finishes, result holds reversed string, return it.
"""
def L6(A6):
    result = ""
    for char in A6:
        result = char + result
    return result
print(L6("xyz"), L6("47"), L6("PQ"))  # Expected 'zyx'; '74'; 'QP'

# Q7(EASY):
"""
Step‑by‑step reasoning:
Input list is guaranteed non‑empty.
Take first element as initial maximum value.
Loop over remaining elements in list.
If current element bigger than stored maximum, update maximum value.
At end return stored maximum number.
"""
def L7(A7):
    current_max = A7[0]
    for num in A7:
        if num > current_max:
            current_max = num
    return current_max
print(L7([1, 9, 3]), L7([-5, -2, -9]), L7([7]))  # Expected 9; -2; 7

# Q8(EASY):
"""
Step‑by‑step reasoning:
Need new output list, keep order of first occurrence.
Create empty new list.
Loop over input items.
If item is not already inside new list, append it.
Duplicate items get skipped. Return new list after loop.
"""
def L8(A8):
    new_list = []
    for item in A8:
        if item not in new_list:
            new_list.append(item)
    return new_list
print(L8([1, 2, 2, 3]), L8(["a", "a"]), L8([]))  # Expected [1, 2, 3]; ['a']; []

# Q9(EASY):
"""
Step‑by‑step reasoning:
Formula given F = c * 9 / 5 +32.
Take celsius input c, compute formula directly.
Return floating‑point Fahrenheit result.
"""
def L9(A9):
    return A9 * 9 / 5 + 32
print(L9(0), L9(60), L9(-70))  # Expected 32.0; 140.0; -94.0

# Q10(EASY):
"""
Step‑by‑step reasoning:
Base case: fibonacci(0)=0, fibonacci(1)=1.
For n >=2 use iterative loop to avoid recursion overhead.
Update two variables a,b each iteration to hold last two Fibonacci numbers.
Return b as n‑th Fibonacci number.
"""
def L10(A10):
    if A10 == 0:
        return 0
    elif A10 == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, A10 + 1):
        a, b = b, a + b
    return b
print(L10(0), L10(1), L10(10))  # Expected 0; 1; 55

# Q11(MEDIUM):
"""
Step‑by‑step reasoning:
Binary search works only for sorted ascending array.
Set left pointer to start index 0, right pointer to last index.
While left <= right: compute middle index.
If middle element matches target return middle index.
If middle value smaller than target, move left pointer to mid+1.
Else move right pointer to mid‑1.
If loop exits without finding target return -1.
"""
def L11(A11, B11):
    left = 0
    right = len(A11) - 1
    while left <= right:
        mid = (left + right) // 2
        if A11[mid] == B11:
            return mid
        elif A11[mid] < B11:
            left = mid + 1
        else:
            right = mid - 1
    return -1
print(L11([1, 3, 5, 7], 5), L11([1, 3, 5], 4), L11([-3, 0, 9], -3))  # Expected 2; -1; 0

# Q12(MEDIUM):
"""
Step‑by‑step reasoning:
Implement bubble sort algorithm.
Make copy so original input will not be modified.
Outer loop controls total passes.
Inner loop compare adjacent pairs and swap if out‑of‑order.
After sorting complete return sorted list.
"""
def L12(A12):
    a = A12.copy()
    n = len(a)
    for i in range(n):
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a
print(L12([3, 1, 2]), L12([]), L12([5, -1, 5]))  # Expected [1, 2, 3]; []; [-1, 5, 5]

# Q13(MEDIUM):
"""
Step‑by‑step reasoning:
Matrix addition requires same dimension for two matrices.
Check row count and column count match; return None if mismatch.
Loop row pairs from matrix a and matrix b.
Add corresponding elements, build new row, append to result matrix.
Return new summed matrix.
"""
def L13(A13, B13):
    if len(A13) != len(B13) or len(A13[0]) != len(B13[0]):
        return None
    result = []
    for row_a, row_b in zip(A13, B13):
        new_row = [x + y for x, y in zip(row_a, row_b)]
        result.append(new_row)
    return result
print(L13([[1, 2]], [[3, 4]]), L13([[1]], [[1, 2]]), L13([[-1]], [[1]]))  # Expected [[4, 6]]; None; [[0]]

# Q14(MEDIUM):
"""
Step‑by‑step reasoning:
Two input lists are already sorted ascending.
Cannot call sort() on final merged output.
Use two pointers i,j starting at zero for each list.
Compare element at each pointer, append smaller value to merged list, increment pointer.
When one list exhausts, append remaining elements of other list.
Return merged sorted new list.
"""
def L14(A14, B14):
    i = j = 0
    merged = []
    while i < len(A14) and j < len(B14):
        if A14[i] < B14[j]:
            merged.append(A14[i])
            i += 1
        else:
            merged.append(B14[j])
            j += 1
    merged.extend(A14[i:])
    merged.extend(B14[j:])
    return merged
print(L14([1, 4], [2, 3]), L14([], [1]), L14([5], [6]))  # Expected [1, 2, 3, 4]; [1]; [5, 6]

# Q15(MEDIUM):
"""
Step‑by‑step reasoning:
Words separated by whitespace; multiple spaces treated as single separator.
String split() without arguments automatically handles multiple spaces.
Split input sentence into word list.
Return length of word list as word count integer.
"""
def L15(A15):
    words = A15.split()
    return len(words)
print(L15("hello world"), L15(" a b c "), L15(""))  # Expected 2; 3; 0

# Q16(MEDIUM):
"""
Step‑by‑step reasoning:
Rotate square matrix 90 degrees clockwise.
Do not change original input matrix.
n equals matrix size.
Use list comprehension to compute rotated position for each element.
Return newly‑built rotated matrix.
"""
def L16(A16):
    n = len(A16)
    return [[A16[n - 1 - j][i] for j in range(n)] for i in range(n)]
print(L16([[1, 2], [3, 4]]), L16([[1]]), L16([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))  # Expected [[3, 1], [4, 2]]; [[1]]; [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

# Q17(MEDIUM):
"""
Step‑by‑step reasoning:
Implement insertion sort algorithm.
Make copy of input list to protect original data.
Start loop from index 1, treat element as key to insert.
Shift larger elements to right until correct position found for key.
Place key into correct slot, continue loop.
Return sorted list.
"""
def L17(A17):
    a = A17.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and key < a[j]:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a
print(L17([4, 2, 9]), L17([]), L17([3, 3, 1]))  # Expected [2, 4, 9]; []; [1, 3, 3]

# Q18(MEDIUM):
"""
Step‑by‑step reasoning:
Anagram check: ignore spaces and letter case.
Remove spaces from both input strings and convert to lower case.
Sort characters of both processed strings.
If sorted character sequences are identical return True else False.
"""
def L18(A18, B18):
    s1 = A18.replace(" ", "").lower()
    s2 = B18.replace(" ", "").lower()
    return sorted(s1) == sorted(s2)
print(L18("listen", "silent"), L18("a b", "ba"), L18("abc", "abd"))  # Expected True; True; False

# Q19(MEDIUM):
"""
Step‑by‑step reasoning:
Two‑sum problem: find two distinct indices whose values add up to target.
Guaranteed exactly one valid solution exists.
Double nested loops: outer i index, inner j > i index.
Check nums[i]+nums[j]==target, return list [i,j] once found.
"""
def L19(A19, B19):
    for i in range(len(A19)):
        for j in range(i + 1, len(A19)):
            if A19[i] + A19[j] == B19:
                return [i, j]
    return []
print(L19([2, 7, 11], 9), L19([1, 2], 5), L19([3, 3], 6))  # Expected [0, 1]; []; [0, 1]

# Q20(MEDIUM):
"""
Step‑by‑step reasoning:
Flatten one‑level nested list.
Create empty flat output list.
Loop over every element in nested input.
If element itself is list, extend flat list with its contents.
Else append single element directly.
Return final one‑dimensional flat list.
"""
def L20(A20):
    flat = []
    for elem in A20:
        if isinstance(elem, list):
            flat.extend(elem)
        else:
            flat.append(elem)
    return flat
print(L20([1, [2, 3], 4]), L20([]), L20([[1], [2]]))  # Expected [1, 2, 3, 4]; []; [1, 2]

# Q21(HARD):
"""
Step‑by‑step reasoning:
Rod‑cutting dynamic programming problem.
dp array stores maximum value for each rod length.
For each possible total rod length, try every possible cut position.
Compute value of cut piece plus dp value for remaining rod segment.
Keep track of maximum obtainable value, fill dp table.
Return dp[rod_length] as answer.
"""
def L21(A21, B21):
    dp = [0] * (B21 + 1)
    for length in range(1, B21 + 1):
        max_val = 0
        for cut in range(length):
            max_val = max(max_val, A21[cut] + dp[length - cut - 1])
        dp[length] = max_val
    return dp[B21]
print(L21([1, 5, 8, 9], 4), L21([1], 1), L21([0, 0, 0], 3))  # Expected 10; 1; 0

# Q22(HARD):
"""
Step‑by‑step reasoning:
Breadth‑first search using adjacency dictionary graph representation.
Maintain visited list for traversal sequence record.
Use queue for BFS processing, start from start_node.
Pop front element of queue; if not visited add to visited list.
Enqueue all its adjacent neighbours.
Return visited list as traversal order.
"""
def L22(A22, B22):
    visited = []
    queue = [B22]
    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.append(node)
            queue.extend(A22[node])
    return visited
print(L22({"A": ["B", "C"], "B": ["D"], "C": [], "D": []}, "A"), L22({"A": []}, "A"), L22({"X": ["Y"], "Y": ["X"]}, "X"))  # Expected ['A', 'B', 'C', 'D']; ['A']; ['X', 'Y']

# Q23(HARD):
"""
Step‑by‑step reasoning:
Dijkstra shortest‑path algorithm for weighted graph.
Initialize all node distances to infinity, start node distance set zero.
Use min‑heap priority queue to expand smallest‑distance node first.
For each neighbour calculate tentative distance.
Update distance and push new state to heap if shorter path discovered.
Finally return distance dictionary.
"""
def L23(A23, B23):
    import heapq
    distances = {node: float("inf") for node in A23}
    distances[B23] = 0
    heap = [(0, B23)]
    while heap:
        current_dist, u = heapq.heappop(heap)
        if current_dist > distances[u]:
            continue
        for v, w in A23[u].items():
            dist = current_dist + w
            if dist < distances[v]:
                distances[v] = dist
                heapq.heappush(heap, (dist, v))
    return distances
print(L23({"A": {"B": 1}, "B": {"C": 2}, "C": {}}, "A"), L23({"A": {}}, "A"), L23({"A": {"B": 5, "C": 2}, "B": {}, "C": {"B": 1}}, "A"))  # Expected {'A': 0, 'B': 1, 'C': 3}; {'A': 0}; {'A': 0, 'B': 3, 'C': 2}

# Q24(HARD):
"""
Step‑by‑step reasoning:
Longest common subsequence solved with dynamic programming table.
Create dp table size (m+1)*(n+1). m,n length of two input strings.
If characters match, take diagonal dp value plus one.
If not match take maximum value from top cell or left cell.
Fill whole dp table, answer stored at dp[m][n], return integer length.
"""
def L24(A24, B24):
    m, n = len(A24), len(B24)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if A24[i-1] == B24[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
print(L24("abc", "ac"), L24("abc", "def"), L24("", "abc"))  # Expected 2; 0; 0

# Q25(HARD):
"""
Step‑by‑step reasoning:
Depth‑first‑search recursive implementation for adjacency dict graph.
Maintain visited list to store visiting sequence order.
Define nested recursive dfs helper function.
When visiting new node add it to visited list, recursively visit each neighbour.
Trigger recursion starting from start_node, then return visited list.
"""
def L25(A25, B25):
    visited = []
    def dfs(node):
        if node not in visited:
            visited.append(node)
            for neighbour in A25[node]:
                dfs(neighbour)
    dfs(B25)
    return visited
print(L25({"A": ["B", "C"], "B": [], "C": []}, "A"), L25({"A": []}, "A"), L25({"A": ["B"], "B": ["C"], "C": []}, "A"))  # Expected ['A', 'B', 'C']; ['A']; ['A', 'B', 'C']

# Q26(HARD):
"""
Step‑by‑step reasoning:
0‑1 knapsack dynamic programming solution.
dp[i][j] represents max value using first i items with capacity j.
Loop each item and each possible bag capacity.
If item weight fits remaining capacity choose take or skip item, pick maximum value.
Otherwise we must skip current item, copy previous row value.
Return dp[n][capacity] as maximum achievable value.
"""
def L26(A26, B26, C26):
    n = len(B26)
    dp = [[0]*(A26+1) for _ in range(n+1)]
    for i in range(1, n+1):
        w = B26[i-1]
        v = C26[i-1]
        for j in range(1, A26+1):
            if w <= j:
                dp[i][j] = max(dp[i-1][j], dp[i-1][j-w] + v)
            else:
                dp[i][j] = dp[i-1][j]
    return dp[n][A26]
print(L26(5, [1, 2, 3], [6, 10, 12]), L26(0, [1], [5]), L26(3, [4, 5], [10, 20]))  # Expected 22; 0; 0

# Q27(HARD):
"""
Step‑by‑step reasoning:
Detect cycle inside undirected graph with DFS.
Track visited nodes set.
Pass parent node parameter to avoid mistaking edge back to parent as cycle.
If neighbour already visited and neighbour is not parent → cycle exists return True.
Loop over every disconnected graph component.
Return boolean result whether cycle exists.
"""
def L27(A27):
    visited = set()
    def dfs(node, parent):
        visited.add(node)
        for neighbor in A27[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False
    for start in A27:
        if start not in visited:
            if dfs(start, None):
                return True
    return False
print(L27({"A": ["B"], "B": ["C"], "C": ["A"]}), L27({"A": ["B"], "B": []}), L27({"A": ["B", "C"], "B": ["A"], "C": ["B"]}))  # Expected True; False; True

# Q28(HARD):
"""
Step‑by‑step reasoning:
Levenshtein edit distance dynamic programming algorithm.
dp[i][j] = minimal operations convert word_a first‑i chars to word_b first‑j chars.
Initialize first column and first row for full insert / delete cost.
If characters equal inherit diagonal value with zero cost.
If not equal take minimum cost among insert, delete, replace plus one operation cost.
Return final value dp[m][n].
"""
def L28(A28, B28):
    m = len(A28)
    n = len(B28)
    dp = [[0]*(n+1) for _ in range(m+1)]
    for i in range(m+1):
        dp[i][0] = i
    for j in range(n+1):
        dp[0][j] = j
    for i in range(1,m+1):
        for j in range(1,n+1):
            if A28[i-1]==B28[j-1]:
                dp[i][j]=dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]
print(L28("kitten", "sitting"), L28("abc", "abc"), L28("", "ab"))  # Expected 3; 0; 2

# Q29(HARD):
"""
Step‑by‑step reasoning:
Kahn’s algorithm for topological sort on directed graph.
Calculate in‑degree count for each node.
Initialize queue with all nodes whose in‑degree equals zero.
Remove node from queue, append to topological result list.
Reduce neighbour node in‑degree count, add node to queue if in‑degree becomes zero.
If result length less than total graph nodes → cycle present return None.
Else return topological ordering list.
"""
def L29(A29):
    in_degree = {u:0 for u in A29}
    for u in A29:
        for v in A29[u]:
            in_degree[v] += 1
    queue = [n for n in in_degree if in_degree[n]==0]
    topo_order = []
    while queue:
        node = queue.pop(0)
        topo_order.append(node)
        for neighbor in A29[node]:
            in_degree[neighbor] -=1
            if in_degree[neighbor]==0:
                queue.append(neighbor)
    if len(topo_order)!=len(A29):
        return None
    return topo_order
print(L29({"A": ["B"], "B": []}), L29({"A": ["B"], "B": ["A"]}), L29({"A": [], "B": []}))  # Expected ['A', 'B']; None; ['A', 'B']

# Q30(HARD):
"""
Step‑by‑step reasoning:
Coin‑change dynamic programming minimal‑coin problem.
Set INF as infinite large value, dp array store minimal coins for each amount.
dp[0] = zero coins needed for amount zero.
Iterate each amount from 1 to target_amount.
Try every coin denomination; if coin fits current amount update dp for minimal count.
If final dp[target_amount] remains INF return -1 else return dp value.
"""
def L30(A30, B30):
    INF = float("inf")
    dp = [INF]*(B30+1)
    dp[0]=0
    for amount in range(1, B30+1):
        for c in A30:
            if c <= amount:
                if dp[amount-c] != INF:
                    dp[amount] = min(dp[amount], dp[amount-c]+1)
    return dp[B30] if dp[B30]!=INF else -1
print(L30([1, 2, 5], 11), L30([2], 3), L30([5], 0))  # Expected 3; -1; 0


# Try to run the reference answer:
if __name__ == "__main__":
    pass



