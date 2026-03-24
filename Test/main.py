# f = open('18.txt')
# s = f.readlines()
# # s = [1, 9, 22, 30, 31, 32, 15]
# for i in range(len(s)):
#     s[i] = s[i].replace(',', '.')
# s = list(map(float, s))
# summ = s[0]
# l = []
# for i in range(1, len(s)):
#     if summ>0 and abs(s[i - 1] - s[i]) <= 8:
#         summ += s[i]
#     else:
#         summ = s[i]
#     print(summ)
#     l.append(summ)
# print(int(max(l)))

# f = open('32.txt')
# # f = open('test555.txt')
# s = f.readlines()
# a = []
# b = []
# for i in range(len(s)):
#     s0 = list(map(int, s[i].split()))
#     a.append(s0[0])
#     b.append(s0[1])
# # print(a, b)
# k = a.count(0)
# maxi = -999
# t = 1
# maxt = 1
# print(1)
# for i in range(1633046400, 1634515200 + 3600 * 24 * 7):
#     k += a.count(i)
#     k -= b.count(i)
#     if i >= 1634515200:
#         if k > maxi:
#             maxi = k
#             t = 1
#             maxt = 1
#         elif k == maxi:
#             t += 1
#             if t > maxt:
#                 maxt = t
# print(maxi, maxt)
#
# f = open('26.txt')
# S = 10000
# a = []
# b = []
# s = f.readlines()
# s = list(map(int, s))
# s.sort()
# # print(s)
# for i in s:
#     if 210 <= i <= 220:
#         a.append(i)
#     else:
#         b.append(i)
# b.sort()
# summ = sum(a)
# k = len(a)
# s2 = []
# for i in range(len(b)):
#     if summ + b[i] <= S:
#         summ += b[i]
#         s2.append(b[i])
#         k += 1
#     else:
#         break
# #заменяем грузы
# s2=s2[::-1]
# for i in range(len(s2)):
#     for j in range(len(b)-1,-1,-1):
#         if s2[i]<b[j] and summ + b[j]-s2[i] <=S:
#             summ = summ + b[j]-s2[i]
#             s2[i]=s[j]
#
# print(k)
# print(summ)


# '''КЕГЭ №26078'''
file = open("24_26078.txt")
s = file.readline()

l = 0
min_len = 10 ** 18

for r in range(len(s)):
    a = s[l:r + 1]
    # если букв W больше 90 — сдвигаем левую границу
    while a.count('W') > 90:
        l += 1
        a = s[l:r + 1]
    # пока строка подходит, двигаем левую границу для нахождения минимальной строки
    while a.count('W') == 90 and a.count('2025') >= 110:
        if len(a) < min_len:
            min_len = len(a)
            min_a = a
        l += 1
        a = s[l:r + 1]

print(min_len)

#
# f = open('26.txt')
# k = 210
# n = 600
# s = f.readlines()
# for i in range(len(s)):
#     s[i] = s[i].split()
#     s[i] = int(s[i][0]), int(s[i][1])
# s.sort()
# count  = 0
# maxt = kposled = 0
# time = [0]*k
# ksvob = k
# for i in range (n):
#     for j in range(k):
#         if s[i][0]>time[j]:
#             time[j]=0
#     for j in range(k):
#         if time[j]==0:
#             time[j]=s[i][1]
#             count+=1
#             kposled = j+1
#             break
# print(count, kposled)
