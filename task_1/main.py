list = ("aaaa","bbabab","cdbdb","dabbdb","ebdbdb","fbdbdb")
count = 0
for i in range (len(list)):
    el = list[i]
    if "a" in el:
        count+=1

print(f" Количество строк с символом а: {count}")