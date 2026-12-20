import csv
import json
import requests
def create_sample_csv(filename="students.csv"):
    headers = ["id", "name", "math", "science", "ai_basics"]
    rows = [
        [1, "Aarav Sharma", 88, 92, 95],
        [2, "Priya Reddy", 76, 81, 79],
        [3, "Rohan Verma", 91, 89, 94],
        [4, "Sneha Patel", 64, 70, 68],
        [5, "Karthik Rao", 52, 58, 55],
    ]
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)
def assign_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "D"
def process_student_records(filename="students.csv"):
    students_list = []
    with open(filename, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            math = int(row["math"])
            science = int(row["science"])
            ai_basics = int(row["ai_basics"])

            total = math + science + ai_basics
            average = round(total / 3, 2)
            grade = assign_grade(average)
            student_dict = {
                "id": int(row["id"]),
                "name": row["name"],
                "scores": {
                    "math": math,
                    "science": science,
                    "ai_basics": ai_basics
                },
                "total": total,
                "average": average,
                "grade": grade
            }
            students_list.append(student_dict)
    return students_list

def fetch_supplementary_data(api_url="https://jsonplaceholder.typicode.com/users"):
    try:
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"[ERROR] API request failed: {e}")
        return []
def display_report(records, output_file):
    line = "=" * 96
    divider = "-" * 96
    print("\n" + line)
    print("STUDENT PERFORMANCE & API DIRECTORY REPORT".center(96))
    print(line)
    print(f"{'ID':<4} | {'Name':<15} | {'Total':<6} | {'Avg %':<7} | {'Grade':<6} | {'City':<16} | {'Email'}")
    print(divider)
    for s in records:
        contact = s["contact_info"]
        print(
            f"{s['id']:<4} | "
            f"{s['name']:<15} | "
            f"{s['total']:<6} | "
            f"{s['average']:<7.2f} | "
            f"{s['grade']:<6} | "
            f"{contact['city']:<16} | "
            f"{contact['email']}"
        )
    print(divider)
    topper = max(records, key=lambda x: x["total"])
    class_avg = sum(s["average"] for s in records) / len(records)

    print(f"Total Students : {len(records)}")
    print(f"Class Average  : {class_avg:.2f}%")
    print(f"Top Performer  : {topper['name']} ({topper['total']}/300 - Grade {topper['grade']})")
    print(f"Saved JSON     : {output_file}")
    print(line + "\n")
def main():
    create_sample_csv()
    students = process_student_records()
    api_users = fetch_supplementary_data()

    api_lookup = {user["id"]: user for user in api_users}

    combined_results = []
    for student in students:
        sid = student["id"]
        extra = api_lookup.get(sid, {})
        student["contact_info"] = {
            "email": extra.get("email", "N/A"),
            "city": extra.get("address", {}).get("city", "N/A"),
            "organization": extra.get("company", {}).get("name", "N/A")
        }
        combined_results.append(student)

    output_file = "combined_student_records.json"
    with open(output_file, mode="w") as file:
        json.dump(combined_results, file, indent=4)
    display_report(combined_results, output_file)
if __name__ == "__main__":
    main()
