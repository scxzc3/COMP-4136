# Q1(EASY):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write a Python function L1(A1) that takes a string A1 and returns True if it is a palindrome, False otherwise. Ignore case differences. Do not modify input string.
Only output the Python function.
'''
def L1(A1):
    lower_s = A1.lower()
    return lower_s == lower_s[::-1]
print(L1("abcba"), L1("Abc"), L1(""))  # Expected True; False; True

# Q2(EASY):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Implement a function L2(A2) which computes and returns the factorial of non‑negative integer A2. Factorial of 0 is 1. Raise no exceptions; assume input A2 >=0.
Only output the Python function.
'''
def L2(A2):
    res = 1
    for i in range(2, A2 + 1):
        res *= i
    return res
print(L2(1), L2(6), L2(8))  # Expected 1; 720; 40320

# Q3(EASY):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write function L3(A3). Return True if A3 is a prime integer, else False. Note numbers less than 2 are not primes.
Only output the Python function.
'''
def L3(A3):
    if A3 < 2:
        return False
    for i in range(2, int(A3 ** 0.5) + 1):
        if A3 % i == 0:
            return False
    return True
print(L3(2), L3(9), L3(97))  # Expected True; False; True

# Q4(EASY):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Create function L4(A4): receive a list of integers A4, return total sum of all elements. Do not use built‑in sum() function.
Only output the Python function.
'''
def L4(A4):
    total = 0
    for num in A4:
        total += num
    return total
print(L4([1, 2, 3]), L4([]), L4([-1, 5]))  # Expected 6; 0; 4

# Q5(EASY):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write function L5(A5): count how many vowels(a,e,i,o,u, upper/lower) exist inside input string A5, return integer count.
Only output the Python function.
'''
def L5(A5):
    vowels = {"a", "e", "i", "o", "u"}
    cnt = 0
    for ch in A5.lower():
        if ch in vowels:
            cnt += 1
    return cnt
print(L5("LOVE"), L5("banana"), L5("abcd"))  # Expected 2; 3; 1

# Q6(EASY):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Implement function L6(A6): return reversed version of input string A6, you cannot use the [::-1] slicing shortcut.
Only output the Python function.
'''
def L6(A6):
    result = ""
    for char in A6:
        result = char + result
    return result
print(L6("xyz"), L6("47"), L6("PQ"))  # Expected 'zyx'; '74'; 'QP'

# Q7(EASY):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write function L7(A7): given non‑empty list of numbers A7 return maximum value. Do not call max() built‑in function.
Only output the Python function.
'''
def L7(A7):
    current_max = A7[0]
    for num in A7:
        if num > current_max:
            current_max = num
    return current_max
print(L7([1, 9, 3]), L7([-5, -2, -9]), L7([7]))  # Expected 9; -2; 7

# Q8(EASY):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Define function L8(A8): takes a list A8, returns new list with duplicate elements removed, keep original order of first occurrence.
Only output the Python function.
'''
def L8(A8):
    new_list = []
    for item in A8:
        if item not in new_list:
            new_list.append(item)
    return new_list
print(L8([1, 2, 2, 3]), L8(["a", "a"]), L8([]))  # Expected [1, 2, 3]; ['a']; []

# Q9(EASY):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write function L9(A9): convert Celsius temperature A9 to Fahrenheit value, return float result. Formula F = A9*9/5 +32.
Only output the Python function.
'''
def L9(A9):
    return A9 * 9 / 5 + 32
print(L9(0), L9(60), L9(-70))  # Expected 32.0; 140.0; -94.0

# Q10(EASY):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Implement function L10(A10): return the A10‑th Fibonacci number, Fibonacci(0)=0, Fibonacci(1)=1, A10 is non‑negative integer.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Implement L11(A11, B11). Input A11 is sorted ascending list. Return index of B11 if found; return -1 if B11 not present. Must implement binary search algorithm, avoid linear scan.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write L12(A12): sort input list A12 in‑place in ascending numerical order using bubble sort algorithm, return sorted list.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Implement L13(A13, B13): receive two 2‑d matrices (list of lists). Return new matrix which is element‑wise sum. If dimension mismatch return None.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write function L14(A14, B14): take two ascending‑sorted lists, merge and return one new sorted list. Do not directly call sort() on final merged list.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Implement L15(A15): count number of words in input string A15. Words separated by whitespace characters, ignore multiple consecutive spaces.
Only output the Python function.
'''
def L15(A15):
    words = A15.split()
    return len(words)
print(L15("hello world"), L15(" a b c "), L15(""))  # Expected 2; 3; 0

# Q16(MEDIUM):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write function L16(A16): rotate a square 2D matrix A16 90 degrees clockwise and return rotated matrix, do not modify original input matrix.
Only output the Python function.
'''
def L16(A16):
    n = len(A16)
    return [[A16[n - 1 - j][i] for j in range(n)] for i in range(n)]
print(L16([[1, 2], [3, 4]]), L16([[1]]), L16([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))  # Expected [[3, 1], [4, 2]]; [[1]]; [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

# Q17(MEDIUM):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Implement L17(A17): perform insertion sort for numeric list A17, return sorted ascending list.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write function L18(A18, B18): return True if two input strings A18 and B18 are anagrams of each other, ignore spaces and letter case.
Only output the Python function.
'''
def L18(A18, B18):
    s1 = A18.replace(" ", "").lower()
    s2 = B18.replace(" ", "").lower()
    return sorted(s1) == sorted(s2)
print(L18("listen", "silent"), L18("a b", "ba"), L18("abc", "abd"))  # Expected True; True; False

# Q19(MEDIUM):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Implement function L19(A19, B19): given list A19 of integers and target B19, return list containing indices of two distinct elements adding up to target B19. Assume exactly one valid pair exists.
Only output the Python function.
'''
def L19(A19, B19):
    for i in range(len(A19)):
        for j in range(i + 1, len(A19)):
            if A19[i] + A19[j] == B19:
                return [i, j]
    return []
print(L19([2, 7, 11], 9), L19([1, 2], 5), L19([3, 3], 6))  # Expected [0, 1]; []; [0, 1]

# Q20(MEDIUM):
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write function L20(A20): takes 1‑level nested list A20, return one flat list with all values, remove inner list layers.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Implement dynamic programming solution for L21(A21, B21). A21[i] gives value for rod piece of length i+1. Compute maximum obtainable value for given rod length B21, use dynamic programming approach.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write function L22(A22, B22). A22 is graph represented as adjacency dictionary. Perform Breadth‑First‑Search starting from start node B22, return list of visited nodes in traversal order.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Implement L23(A23, B23): Dijkstra shortest‑path algorithm. A23 is adjacency dict with weighted edges. Return dictionary storing shortest distance from start node B23 to every reachable node.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Solve L24(A24, B24): use dynamic programming, return integer length of longest common subsequence of two input strings A24 and B24.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Implement L25(A25, B25): Depth‑First‑Search for adjacency‑dict graph A25 from start node B25, return list for traversal visiting sequence.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write L26(A26, B26, C26): 0‑1 knapsack dynamic programming. Given bag capacity A26, item weight list B26 and item value list C26, return maximum value achievable without exceeding capacity.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Implement function L27(A27): input adjacency dictionary A27 for undirected graph, return boolean True if graph contains cycle, False if acyclic.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write L28(A28, B28): dynamic programming calculate Levenshtein edit distance, minimal number insert/delete/replace operations to turn A28 into B28, return integer distance.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Implement L29(A29): directed acyclic graph represented as adjacency dict A29, return one valid topological ordering list of nodes. If cycle exists return None.
Only output the Python function.
'''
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
'''
# Example 1
Task: Write a Python function A(x). It takes integer x and returns x multiplied by 5.
def A(x):
    return x * 5

# Example 2
Task: Write a Python function B(x, y). It returns result of x plus y.
def B(x, y):
    return x + y

# Now solve the new task
Task : Write function L30(A30, B30): dynamic programming solution. Given coin denominations list A30 and target amount B30, return minimal number coins needed to make target amount. Return -1 if cannot form target amount.
Only output the Python function.
'''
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

