names = ["Nguyễn Văn Cường","Nguyễn Tiến Cường","Ngô Văn Bình","Lê Thanh Bình"]

name = "Cường"
print(f"Hiển thị những người có tên: {name}")

for val in names:
    if name.strip().lower() in val.strip().lower():
        print(val)