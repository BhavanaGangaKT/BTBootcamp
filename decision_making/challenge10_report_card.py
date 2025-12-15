def student_report(name, s1, s2, s3):
    """
    Calculates total, average, and class
    """
    total = s1 + s2 + s3
    average = total / 3

    if average >= 60:
        result = "1st Class"
    elif average >= 50:
        result = "2nd Class"
    elif average >= 35:
        result = "Pass Class"
    else:
        result = "Fail"

    return total, average, result
