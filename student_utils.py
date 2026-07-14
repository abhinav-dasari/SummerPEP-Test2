def get_grade(avg,pass_marks=40):
    if avg <pass_marks:
        return "f"
    elif avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 40:
        return "D"

def  calculate_average(*marks):
    return sum(marks)/len(marks)