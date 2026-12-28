def binary_search(a, value):
    low, hight, step = 0, len(a)-1, 0

    while low<=hight:
        mid = (low+hight) // 2
        step += 1

        if a[mid] == value:
            index_left, index_right = mid,mid
            while index_left>=0 and a[index_left] == value:
                index_left  -= 1

            while index_right<=len(a)-1 and a[index_right] == value:
                index_right += 1

            return index_left+1, index_right-1, step
        
        elif a[mid] > value:
            hight = mid -1
        else:
            low = mid + 1
    return None, None, step


a = [2,6,3,5,67,3,5,3,5,6,3,5,6]
a.sort()
print(a)
value = 5
index_left, index_right ,step = binary_search(a,value)

if index_left is not None:
    print(f"Tìm thấy phần tử {value} trong mảng ở các vị trí: ")
    for i in range(index_left, index_right+1):
        print(i," ",end="")

    print(f"\nSố lần tìm kiếm: {step}")
else:
    print(f"Không tìm thấy phần tử nào có giá trị: {value}")

