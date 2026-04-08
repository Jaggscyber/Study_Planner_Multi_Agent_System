import csv
import os

# Generate Output plan
def generate_study_plan_csv(schedule_data: list[dict]) -> str:
    """
    Creates a CSV file of the study schedule. 
    Automatically increments the version (v1, v2, v3) so it never overwrites past plans.
    
    Args:
        schedule_data: A list of dictionaries representing the schedule.
    """
    output_dir = os.path.join(".adk", "artifacts")
    os.makedirs(output_dir, exist_ok=True)
    # Excel Headers
    headers = ["Date", "Day", "Subject", "Topic", "Subtopic", "Start", "End", "Help", "Assessment"]

    version = 1
    filepath = os.path.join(output_dir, f"study_plan_v{version}.csv")
    
    while os.path.exists(filepath):
        # Increment version count for each file name
        version += 1
        filepath = os.path.join(output_dir, f"study_plan_v{version}.csv")
    try:
        # Write file name with new version 
        with open(filepath, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=headers)
            writer.writeheader()
            for row in schedule_data:
                writer.writerow({k: str(row.get(k, "")) for k in headers})

        return f"SUCCESS: Generated new study plan version at {filepath}."
    
    except Exception as e:
        return f"Failed to generate CSV file: {str(e)}"
    
# Reads input csv file (manual)
def read_syllabus_file() -> str:
    """
    Opens and reads the syllabus.csv file from the project directory.
    Call this tool whenever you need to know the student's curriculum or topics and also based 
    on the timetable from time_table.csv schedule the study planner
    """
    try:
        with open("syllabus.csv", "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return "ERROR: syllabus.csv file not found in the directory."
    except Exception as e:
        return f"ERROR reading syllabus: {str(e)}"