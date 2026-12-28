def binary_search(a, value, low, hight):
    if low <= hight:
        mid = (low + hight) // 2
        if a[mid] == value:
            return mid
        elif a[mid] > value:
            return binary_search(a, value, low, mid-1)
        else:
            return binary_search(a, value, mid+1, hight)
    
    return None

a = ["Cường","Tiến","Đức", "Nam", "Công", "Hạnh"]
a.sort()
print(a)
value = "Đức"

index = binary_search(a, value, 0, len(a)-1)

if index is not None:
    print(f"Tìm thấy {value} trong danh sách ở vị trí: {index}")
else:
    print(f"Không tìm thấy {value} trong danh sách")