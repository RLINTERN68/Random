import matplotlib.pyplot as plt
def plot_scores(students):
    names=[student["name"] for student in students]
    scores=[student["score"] for student in students]
    plt.figure()
    plt.bar(names,scores)
    plt.xlabel("Students")
    plt.ylabel("Scores")
    plt.title("Student Test Scores")

    plt.show()
