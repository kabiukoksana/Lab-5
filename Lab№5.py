import math

F = [
    [6, 7, 8, 2],
    [4, 3, 5, 4],
    [8, 3, 4, 3],
    [5, 9, 3, 2],
    [7, 4, 6, 4]
]

p = [0.25, 0.25, 0.25, 0.25]

b = []
d = []
cv = []
sv = []
csv = []

for row in F:
    b_k = 0
    for j in range(4):
        b_k += row[j] * p[j]
    b.append(round(b_k, 3))
    
    d_k = 0
    sv_k = 0
    for j in range(4):
        diff = row[j] - b_k
        d_k += p[j] * (diff ** 2)
        if row[j] < b_k:
            sv_k += p[j] * (diff ** 2)
            
    d.append(round(d_k, 3))
    sv.append(round(sv_k, 3))
    
    sigma = math.sqrt(d_k)
    ssv = math.sqrt(sv_k)
    
    cv.append(round(sigma / b_k, 3))
    csv.append(round(ssv / b_k, 3))

print("B+:", b)
print("D:", d)
print("CV:", cv)
print("SV:", sv)
print("CSV:", csv)

print("а) Макс. дохід (Байєс): x" + str(b.index(max(b)) + 1))
print("б) Мін. ризик (дисперсія): x" + str(d.index(min(d)) + 1))
print("б) Мін. ризик (коеф. варіації): x" + str(cv.index(min(cv)) + 1))
print("б) Мін. ризик (семіваріація): x" + str(sv.index(min(sv)) + 1))
print("б) Мін. ризик (коеф. семіваріації): x" + str(csv.index(min(csv)) + 1))