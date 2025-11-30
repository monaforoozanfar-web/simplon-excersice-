# مرحله 1: ساختن گرید 1000x1000 با مقدار 0 (همه چراغ‌ها خاموش)
grid = []
for i in range(1000):
    row = []
    for j in range(1000):
        row.append(0)
    grid.append(row)

# مرحله 2: تعریف دستورات
instructions = [
    "turn on 887,9 through 959,629",
    "turn on 454,398 through 844,448",
    "turn off 539,243 through 559,965",
    "turn off 370,819 through 676,868",
    "turn off 145,40 through 370,997",
    "turn off 301,3 through 808,453",
    "turn on 351,678 through 951,908",
    "toggle 720,196 through 897,994",
    "toggle 831,394 through 904,860"
]

# مرحله 3: تابعی برای اعمال هر دستور
def apply_instruction(command):
    parts = command.split()
    
    if parts[0] == "toggle":  # اگر دستور toggle است
        x1, y1 = map(int, parts[1].split(","))
        x2, y2 = map(int, parts[3].split(","))
        for y in range(y1, y2+1):
            for x in range(x1, x2+1):
                grid[y][x] = 1 - grid[y][x]  # تغییر وضعیت چراغ
    else:  # اگر turn on یا turn off است
        mode = 1 if parts[1] == "on" else 0
        x1, y1 = map(int, parts[2].split(","))
        x2, y2 = map(int, parts[4].split(","))
        for y in range(y1, y2+1):
            for x in range(x1, x2+1):
                grid[y][x] = mode  # روشن یا خاموش کردن

# مرحله 4: اجرای همه دستورات
for cmd in instructions:
    apply_instruction(cmd)

# مرحله 5: شمردن چراغ‌های روشن
count_on = 0
for row in grid:
    for light in row:
        if light == 1:
            count_on += 1

print("Number of lights ON:", count_on)
