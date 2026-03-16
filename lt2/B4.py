c = input("nhập ký tự: ")

print(f"Số lượng ký tự khoảng trắng : {c.count(' ')}")

sh = 0
st=0
scs=0
sktdb=0
sna=0
spa=0

for i in c:
    if i.isupper():
        s += 1

print(f"Số lượng chữ cái in hoa: {s}")

for i in c:
    if i.islower():
        st += 1

print(f"Số lượng chữ cái in thường: {st}")

for i in c:
    if i.isdigit():
        scs += 1

print(f"Số lượng chữ cái in thường: {scs}")

for i in c:
    if not i.isupper() and i.islower() and i.isdigit() and c.count(' '):
        sktdb +=1
print(f"Số lượng ký tự đặc biệt: {sktdb}")

for i in c:
    if i.lower() in "aeiou":
        sna += 1

print(f"Số lượng nguyên âm: {sna}")

for i in c:
    if i.isalpha() and i.lower() not in "aeiou":
        spa += 1

print(f"Số lượng nguyên âm: {spa}")