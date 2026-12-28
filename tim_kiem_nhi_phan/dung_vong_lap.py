def binary_search(a, value):
    low, hight, step = 0, len(a)-1, 0

    while low<=hight:
        mid = (low+hight) // 2
        step += 1

        if a[mid] == value:
            return mid, step
        elif a[mid] > value:
            hight = mid -1
        else:
            low = mid + 1
    return None, step


a = [2,6,3,5,67,3,5,3,5,6,3,5,6]
a.sort()
print(a)
value = 5
index,step = binary_search(a,value)

if index is not None:
    print(f"Tìm thấy phần tử {value} trong mảng ở vị trí {index}")
    print(f"Số lần tìm kiếm: {step}")
else:
    print(f"Không tìm thấy phần tử nào có giá trị: {value}")
