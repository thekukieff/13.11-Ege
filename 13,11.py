# def Del(n,m):
#     return n%m == 0
#
# def F(x,A):
#     return Del(108,A) and ((not(Del(x,A))) <= ((Del(x,42)) <= (not(Del(x,68)))))
#
#
# for A in range(1,1000):
#     if all(F(x,A) for x in range(1,10000)):
#         print(A)

#
# def F(x,y,A):
#     return (3*y + 2*x != 130) or (3*x > A) or (2*y > A)
#
# for A in range(1,1000):
#     if all(F(x,y,A) for x in range(1,1000) for y in range(1,1000)):
#         print(A)

#
# def F(x,y,A):
#     return ((x - 30 < A) and (15 - y < A)) or (x*(y+3) > 60)
#
# for A in range(1,1000):
#     if all(F(x,y,A) for x in range(1,1000) for y in  range(1,1000)):
#         print(A)
#
# def Del(m,n):
#     return m%n == 0
#
# def F(x,A):
#     return (Del(130, A)) and (((not(Del(x,A))) and (Del(x,38))) <= (not(Del(x, 78))))
#
# for A  in range(1,1000):
#     if all(F(x,A) for x in range(1,10000)):
#         print(A)

# def F(x,y,A):
#     return (4*y + 3*x != 65) or (x>A) or (3*y > A)
#
# for A in range(1,1000):
#     if all(F(x,y,A) for x in range(1,1000) for y in range(1,1000)):
#         print(A)


# def F(x,A):
#     return (((x&13 != 0) or (x&39 == 0)) <= (x&13 != 0)) or ((x&A == 0) and (x&13 == 0))
#
# for A in range(1,1000):
#     if all(F(x,A) for x in range(1,1000)):
#         print(A)

# def F(p,q,a,x):
#
#     return ((x in a) <= (x in p)) and ((x in q) <= (not(x in a)))
#
# p = [2,4,6,8,10,12,14,16,18,20]
# q = [int(i) for i in range(5,51,5)]
#
# a = []
#
# for x in set(p+q):
#     if not(F(p,q,a,x)):
#         a.append(x)
# print(len(a))

# def Del(n,m):
#     return n%m == 0
#
# def F(x,b,A):
#     return not((Del(x,12)) and (x in b) and (not(Del(x,A))))
#
# B = [int(i) for i in range(70,81)]
#
# count_ = 0
# for A in range(1,1000):
#     if all(F(x,B,A) for x in range(1,1000)):
#         count_ +=1
# print(count_)
#

# def F(x,A,p,q):
#     return ((x in A) <= (x in p)) or (x in q)
#
# P = [i for i in range(43,50)]
# Q = [i for i in range(44,54)]
# A = []
#
# for z in range(43,54):
#     if all(F(x,A,P,Q) for x in range(1,1000)):
#         A.append(z)
# print(len(A))

# def Del(n,m):
#     return n%m == 0
#
# def F(x,A):
#     return (Del(A,35)) and (Del(730, x) <= ( (not(Del(A,x))) <= (not(Del(110,x)))))
#
# for A in range(1,1000):
#     if all(F(x,A) for x in range(1,1000)):
#         print(A)

# def Del(m,n):
#     return m%n == 0
#
# def F(x,A):
#     return ((Del(x,A)) and (A<10)) or ((not(Del(x,44))) and (not(Del(x,99))) and (A<10))
#
# for A in range(1,1000):
#     if all(F(x, A) for x in range(1,1000)):
#         print(A)
# count_ = 0
#
# def F(x,y,A):
#     return ((x>8) <= (x*x +3*x >= A)) and ((y**2 +5*y > A) <= (y>=4))
#
# for A in range(1,1000):
#     if all(F(x,y,A) for x in range(1000) for y in range(1000)):
#         count_ +=1
#
# print(count_)
#
# def F(x,A):
#     return (x&49 != 0) <= ((x&33 == 0) <= (x&A != 0))
#
# for A in range(10000):
#     if all(F(x,A) for x in range(1,1000)):
#         print(A)

#
# def F(x,p,a,q):
#     return ((x in p) and (not(x in a))) <= (not(x in q))
#
# P = [int(i) for i in range(10,26)]
# Q = [int(i) for i in range(28,41)]
#
# A = []
#
# for z in range(10,41):
#     if all(F(x,P,Q,A) for x in range(1,1000)):
#         print(A)

def F(x,y,A):
    return ((x<=9) <= (x*x <= A)) and ((y*y <= A) <= (y<=10))

for A in range(1,2000):
    if all(F(x,y,A) for x in range(2000) for y in range(2000)):
        print(A)

