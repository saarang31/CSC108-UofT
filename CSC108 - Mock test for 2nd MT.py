def get_A_students(marks):
    lst = []
    for ID,grade in marks.items():
        if grade >= 80:
            lst.append(ID)
    return lst
