def calculate_average_score(students):
    total_score=sum(student["score"] for student in students)
    return total_score/len(students)