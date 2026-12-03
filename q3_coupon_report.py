# HW11
# 姓名：李文彤
# 學號：D1485053
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id, "末三碼：", tail, "S：", S)

records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]
print("原始資料")
for item in records:
    print(item)

for test in [1, 2]:
    if test == 2:
        records[5]["visits"] = 3
    print(student_id, "測試", test, "R6設定", records[5])
    counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
    total_visits = 0
    total_orders = 0
    for record in records:
        raw = record["raw_orders"]
        visits = record["visits"]
        if raw is None:
            status = "缺漏"
        else:
            try:
                orders = int(raw)
            except ValueError:
                status = "格式錯誤"
            else:
                if 0 <= orders <= visits:
                    status = "有效"
                else:
                    status = "範圍錯誤"
        counts[status] += 1
        if status == "有效":
            total_visits += visits
            total_orders += orders
            rate = None
            if visits > 0:
                rate = orders / visits
            print(record["id"], status, "兌換", orders, "轉換率", rate)
        else:
            print(record["id"], status)
    rate = None
    if total_visits > 0:
        rate = total_orders / total_visits
    print(counts, "合計", sum(counts.values()))
    print("有效總人次", total_visits, "總兌換", total_orders, "加總轉換率", rate)

