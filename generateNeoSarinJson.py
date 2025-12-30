import csv
import json
from datetime import datetime

def main(contestants_file, problems_file, submissions_file, output_file):
    # Read contestants
    contestants = []
    with open(contestants_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=1):
            # row: {"name": "...", "fullname": "..."}
            contestants.append({"id": i, "name": row["fullname"]})
    
    # Read problems
    problems = []
    with open(problems_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        # We'll assign indexes A, B, C, ... in order
        index_map = {}
        for i, row in enumerate(reader):
            index = chr(ord('A') + i)
            problems.append({"index": index})
            index_map[row["problem-codes"]] = index
    
    # Result code mapping
    result_map = {
        "15": "AC",
        "14": "WA",
        "13": "TLE",
        "12": "RTE",
        "11": "CTE",
        "20": "IE"
    }
    
    # We assume contest start time is 2024-11-23 22:00:00 for time calculation
    # Adjust as needed.
    contest_start = datetime(2024, 11, 23, 21, 0, 0)
    
    # Read submissions
    submissions = []
    with open(submissions_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # row: {"user name": "...", "contest code": "...", "submission date": "...", "result code": "..."}
            user = row["user name"]
            problem_code = row["contest code"]
            submission_dt_str = row["submission date"]
            result_code = row["result code"]
            
            # Convert time to timeSubmitted (in minutes from start)
            submission_dt = datetime.strptime(submission_dt_str, "%Y-%m-%d %H:%M:%S")
            time_diff = submission_dt - contest_start
            time_submitted = int(time_diff.total_seconds() // 60)
            
            # Find contestant name
            # We have contestant 'id' and 'name' but we only need 'name' here
            # We must map user name from the code to full name:
            # contestants file lines are "name, fullname"
            # user corresponds to "name" field. Let's just look it up from the loaded contestants:
            # We already have a list of contestants but did not store a direct map. Let's build one:
            
            # Build a map from code -> fullname
            # We'll do this once outside the loop for efficiency
            # Let's refactor slightly to build a map:
            
    # Rewind and build a map from code (short name) to fullname from contestants
    code_to_fullname = {}
    with open(contestants_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            code_to_fullname[row["name"]] = row["fullname"]
    
    # Re-read the submissions now that we have the map (or we can just do inside the loop if we keep code above)
    submissions = []
    with open(submissions_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            user = row["user name"]
            problem_code = row["contest code"]
            submission_dt_str = row["submission date"]
            result_code = row["result code"]
            
            submission_dt = datetime.strptime(submission_dt_str, "%Y-%m-%d %H:%M:%S")
            time_diff = submission_dt - contest_start
            time_submitted = int(time_diff.total_seconds() // 60)
            
            contestant_name = code_to_fullname.get(user, user)
            problem_index = index_map.get(problem_code, "A")  # default to "A" if not found
            
            verdict = result_map.get(result_code, "IE")  # default to 'IE' if unknown
            
            submissions.append({
                "timeSubmitted": time_submitted,
                "contestantName": contestant_name,
                "problemIndex": problem_index,
                "verdict": verdict
            })

    # Construct the final JSON
    data = {
        "contestMetadata": {
            "duration": 300,
            "frozenTimeDuration": 60,
            "name": "Trial Contest",
            "type": "ICPC"
        },
        "problems": problems,
        "contestants": contestants,
        "verdicts": {
            "accepted": ["AC"],
            "wrongAnswerWithPenalty": ["WA", "TLE", "RTE"],
            "wrongAnswerWithoutPenalty": ["CTE", "IE"]
        },
        "submissions": submissions
    }

    # Write to output
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)


if __name__ == "__main__":
    # Example usage:
    # python script.py contestants.csv problems.csv submissions.csv output.json
    import sys
    if len(sys.argv) != 5:
        print("Usage: python script.py <contestants.csv> <problems.csv> <submissions.csv> <output.json>")
        sys.exit(1)
    
    contestants_file = sys.argv[1]
    problems_file = sys.argv[2]
    submissions_file = sys.argv[3]
    output_file = sys.argv[4]
    
    main(contestants_file, problems_file, submissions_file, output_file)

