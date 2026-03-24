# 📊 Grade Evaluator & Archiver

## 🧾 Overview
This project is a Python and Bash-based system that:
- Evaluates student grades from a CSV file
- Validates grading rules and weight distributions
- Calculates GPA and determines pass/fail status
- Identifies assignments eligible for resubmission
- Archives grade files automatically using a shell script

---

## 📁 Project Structure

├── grade-evaluator.py # Python script for grade processing
├── organizer.sh # Bash script for archiving and logging
├── grades.csv # Input data file (active workspace)
├── archive/ # Folder for archived grade files
├── organizer.log # Log file for archive operations
└── README.md # Project documentation


---

## ▶️ How to Run

### 1. Run the Python Script

```bash
python grade-evaluator.py 

chmod +x organizer.sh

./organizer.sh