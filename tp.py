def nouvDepLineaire(A):
    i = 1
    while i<len(A) and A[i][i-1] == 0:
        i+=1
    if i == len(A):
        return A
    i -= 1
    V = A[i]
    if V[i] == 0:
        j = i+1
        while j < len(A)-1 and A[j][i] == 0:
            j += 1
        if j < len(A)-1:
            A[i] = A[j]
            A[j] = V
            V = A[i]
        else:
            return nouvDepLineaire(A)
    for j in range(i+1,len(A)):
        A[j] = combineVect(V, A[j], i)
    return nouvDepLineaire(A)

def findDependanceLineaire(u, A):
    m = len(A)
    lines = []
    for i in range(m):
        lines.append(vector([j for j in A[i]]+[0 if j!=i else 1 for j in range(m+1)]))
    lines.append(vector([j for j in u]+[0 if j!=m else 1 for j in range(m+1)]))
    print(lines)
    nouvDepLineaire(lines)
    print(lines)
    u2 = lines[-1]
    for i in range(len(u)):
        if u2[i] != 0:
            return None
    res = []
    for i in range(len(u), len(u)+m):
        res.append(-u2[i])
    return res

findDependanceLineaire(u, [v3, v2, v1])

findDependanceLineaire(u, [v4, v2, v1])