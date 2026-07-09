import numpy as np

students = []
scores = []

def input_scores():
    n = int(input("请输入学生人数: "))
    for i in range(n):
        name = input(f"请输入第{i+1}个学生姓名: ")
        score = float(input(f"请输入第{i+1}个学生成绩: "))
        students.append(name)
        scores.append(score)
    print("成绩录入成功！")

def show_statistics():
    if len(scores) == 0:
        print("暂无成绩数据")
        return
    arr = np.array(scores)
    print("========== 成绩统计 ==========")
    print(f"平均分: {arr.mean():.2f}")
    print(f"最高分: {arr.max():.2f}")
    print(f"最低分: {arr.min():.2f}")
    print(f"标准差: {arr.std():.2f}")
    print(f"总人数: {len(scores)}")

def show_ranking():
    if len(scores) == 0:
        print("暂无成绩数据")
        return
    arr = np.array(scores)
    indices = np.argsort(-arr)
    print("========== 成绩排名 ==========")
    print("排名\t姓名\t成绩")
    for rank, idx in enumerate(indices, 1):
        print(f"{rank}\t{students[idx]}\t{scores[idx]}")

def show_distribution():
    if len(scores) == 0:
        print("暂无成绩数据")
        return
    arr = np.array(scores)
    level_a = np.sum(arr >= 90)
    level_b = np.sum((arr >= 80) & (arr < 90))
    level_c = np.sum((arr >= 70) & (arr < 80))
    level_d = np.sum((arr >= 60) & (arr < 70))
    level_e = np.sum(arr < 60)
    print("========== 成绩分布 ==========")
    print(f"优秀(90-100): {level_a}人")
    print(f"良好(80-89): {level_b}人")
    print(f"中等(70-79): {level_c}人")
    print(f"及格(60-69): {level_d}人")
    print(f"不及格(0-59): {level_e}人")

def query_student():
    if len(scores) == 0:
        print("暂无成绩数据")
        return
    name = input("请输入要查询的学生姓名: ")
    found = False
    for i in range(len(students)):
        if students[i] == name:
            print(f"姓名: {students[i]}, 成绩: {scores[i]}")
            found = True
            break
    if not found:
        print("未找到该学生")

while True:
    print("")
    print("==============================")
    print("        成绩分析系统")
    print("==============================")
    print("1. 输入成绩数据")
    print("2. 查看成绩统计")
    print("3. 查看成绩排名")
    print("4. 查看成绩分布")
    print("5. 查询学生成绩")
    print("6. 退出系统")
    print("==============================")
    choice = input("请选择: ")
    if choice == "1":
        input_scores()
    elif choice == "2":
        show_statistics()
    elif choice == "3":
        show_ranking()
    elif choice == "4":
        show_distribution()
    elif choice == "5":
        query_student()
    elif choice == "6":
        print("感谢使用，再见！")
        break
    else:
        print("输入有误，请重新选择")
