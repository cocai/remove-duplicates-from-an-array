arr = [9, 2, 5, 2, 3, 4, 4, 5]
arr.sort()
duplikatum_nelkul = []

for i in range(len(arr)):
    szam = arr[i]

    if szam not in duplikatum_nelkul:
        duplikatum_nelkul.append(szam)
print(duplikatum_nelkul)
