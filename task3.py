exam_results = [
    {"student_name": "Анна", "score": 91},
    {"student_name": "Богдан", "score": 58},
    {"student_name": "Вікторія", "score": 75},
    {"student_name": "Григорій", "score": 45}
]

passing_score = 60  # Прохідний бал

for student in exam_results:
    if student["score"] >= passing_score:
        student["passed"] = True
    else:
        student["passed"] = False

for student in exam_results:
    print(student)

#Творче доповнення

for student in exam_results:
    score = student["score"]
    if score >= 90:
        student["grade"] = "A"
    elif score >= 75:
        student["grade"] = "B"
    elif score >= 60:
        student["grade"] = "C"
    elif score >= 50:
        student["grade"] = "D"
    else:
        student["grade"] = "F"

print("\nРезультати з оцінками:")
for student in exam_results:
    status = "склав" if student["passed"] else "не склав"
    print(f'{student['student_name']}: {student["score"]} балів, оцінка {student["grade"]} ({status})')