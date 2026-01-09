from fetch_data import fetch_students_data
from processing import calculate_average_score
from visualization import plot_scores

def main():
    print("Getting student data...")
    students=fetch_students_data()
    average_score=calculate_average_score(students)
    print(f"Average score:{average_score:2f}")
    print("Generating bar chart...")
    plot_scores(students)

if __name__=="__main__":
    main()
