# Student Grade Management System

**Module:** KH4001ENG Engineering Programming and Applications
**Author:** Aya Hasan (Student ID: 202600097)
**School:** School of Engineering, The Knowledge Hub Universities (Coventry University)
**Language:** Python 3
**Repo link:** https://github.com/ayae2608-blip/Milestones
**What the repo is including:** main.py with the final code with no inputs, test_student to use the unittest easily and the milestones for ferther review.


---

## Table of Contents

1. [Project Description](#project-description)
2. [Objectives](#objectives)
3. [Features](#features)
4. [Requirements](#requirements)
5. [System Description](#system-description)
6. [Code Breakdown](#code-breakdown)
7. [Installation](#installation)
8. [Usage](#usage)
9. [Testing](#testing)
10. [Deployment on Raspberry Pi](#deployment-on-raspberry-pi)
11. [Development Process (Version Control)](#development-process-version-control)
12. [Declaration of AI Use](#declaration-of-ai-use)

---

## Project Description

The Student Grade Management System is a Python application that helps teachers manage student records. A teacher can add students, enter their grades, calculate averages and grade results, sort students by performance, and save and retrieve records from a file. The system is built with object-oriented programming and is deployed on a Raspberry Pi and once its ran the below options will be shown. 

<img width="957" height="535" alt="Program Terminal" src="https://github.com/user-attachments/assets/ff24d4cd-ba9f-4351-8879-d6ce87d9186d" />




## Objectives

- Manage student records (name, ID, grades, and student type and if they are a graduate we add a program title otherwise we add their major ).
- Enter and process grades, accepting only valid values from 0 to 100.
- Calculate each student's average grade and final grade as letters from F to A.
- Store and retrieve data using a text file, handling errors safely.
- Apply software development practices: object-oriented programming, testing, version control, documentation, and deployment.

## Features

- Add undergraduate and graduate students.
- Enter and validate grades (0-100).
- Calculate the average grade and the grade for each student.
- Display student information, with a different display for each student type.
- Sort students in ascending order of average grade.
- Save records to a text file and read them back.
- Safe handling of a missing file, invalid grades, and students with no grades.
- Automated test cases.
- Runs on a Raspberry Pi.

## Requirements

**Software**

- Python **[python3.15.exe]**
- Git
- **No external libraries are required (only the standard library modules os to check whether a file exists, and delete the temporary test file so no leftovers are kept, unittest to test the validating values of grades ).**

**Hardware (deployment)**

## Deployment on Raspberry Pi

> **Note:** This project was tested in a simulated environment, not on physical Raspberry Pi hardware. The steps below explain how to deploy and run it on a real Raspberry Pi.

**What you need**
- A Raspberry Pi (any model that runs Raspberry Pi OS)
- A microSD card with Raspberry Pi OS installed
- A power supply
- A monitor and keyboard, or SSH access from another computer
- An internet connection

**Steps**

1. **Set up the Pi.** Install Raspberry Pi OS on the microSD card (using Raspberry Pi Imager), insert it, power on the Pi, and connect it to the network.
2. **Open a terminal** on the Pi, or connect from another computer using SSH:
   ```bash
   ssh <username>@<pi-ip-address>
   ```
3. **Check that Python and Git are installed:**
   ```bash
   python3 --version
   git --version
   ```
   If either is missing, install them:
   ```bash
   sudo apt update
   sudo apt install python3 git -y
   ```
4. **Download the project:**
   ```bash
   git clone https://github.com/(YOUR USER EMAIL)-blip/(Your REPO NAME).git
   cd REPO NAME
   ```
5. **Run the application:**
   ```bash
   python3 main.py
   ```
6. **Verify that it works.** In the menu, check each of these:
   - Add a student (option 1)
   - Enter grades (option 2)
   - Save records (option 5)
   - Exit (option 0), run the program again, and retrieve records (option 6). The saved student should appear.
7. **Run the tests:**
   ```bash
   python3 -m unittest test_student
   ```
   The output should show `Ran 5 tests` and `OK`.

Saved records are stored in `students.txt` in the project folder, so always run the program from that folder.



## System Description

The system follows an object-oriented design with one base class and two subclasses.

- `Student` is the base class that holds the data and behaviour common to all students.
- `UndergraduateStudent` and `GraduateStudent` inherit from `Student` and add their own attribute and their own version of `display_info()`.
- A sorting method orders students by average grade.
- File methods save student records to a text file and read them back.
- The user interface lets a teacher add a student, enter grades, save records, and retrieve records.
- unittesing was used to make sure of all of thhe following (

**Data flow:** the teacher enters data in the interface, the data is stored in `Student` objects, the objects can be processed (average, grade, sort), and the records are saved to or loaded from the text file.

## Code Breakdown

### `Student` (base class)

| Member                | Description                                                |
| --------------------- | ---------------------------------------------------------- |
| `name`                | The student's name                                         |
| `student_id`          | The student's ID                                           |
| `__grades`            | Private list of grades (accessed only through methods)     |
| `get_grades()`        | Returns the student's grades                               |
| `add_grades(grade)`   | Adds a grade after validating that it is between 0 and 100 |
| `calculate_average()` | Returns the average of the grades                          |
| `calculate_grade()`   | Returns the grade based on the average                     |
| `display_info()`      | Displays the student's information                         |

### `UndergraduateStudent(Student)`

- Adds the attribute `major`.
- Overrides `display_info()` to show the major.

### `GraduateStudent(Student)`

- Adds the attribute `program_title`.
- Overrides `display_info()` to show the program title.

### Other functions

| Function                            | Description                                                                  |
| ----------------------------------- | ---------------------------------------------------------------------------- |
| `Grades_sort(students)`             | Sorts students ascending by average grade                                    |
| `save_students(students, filename)` | Writes student records to a text file; the file is closed properly           |
| `read_students(filename)`           | Reads student records from a file; returns safely if the file does not exist |



## Installation

1. Install Python 3 and Git (on a Raspberry Pi they are usually pre-installed; check with `python3 --version` and `git --version`).

2. Clone the repository:
   
   ```bash
   git clone https://github.com/[Aya Abdelhady]/[Milestones].git
   ```

3. Move into the project folder:
   
   ```bash
   cd [Milestones]
   ```

4. Install dependencies (skip if there are none):
   
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the program:
   
   ```bash
   python3 main.py
   ```

2. Use the menu to:
   
   - **Add a student:** enter the name, ID, and student type (and major or program title).
   - **Enter grades:** choose a student and enter grades between 0 and 100.
   - **Save records:** writes all students to `students.txt`.
   - **Retrieve records:** loads students from `students.txt`.
   - **Display and sort:** shows student information and the ranking by average.

**Example session**
<img width="1084" height="677" alt="Screenshot (58)" src="https://github.com/user-attachments/assets/44723ffb-83e9-4d00-ab5b-0698d21aabec" />

Here when the editor chooses to add a student the program first asks whether this student is Grad or Undergrad and then name and Id are inserted, grades are then added according the student id the program calculates avarage and shows all students data when display info is pressed. 



 <img width="556" height="941" alt="image" src="https://github.com/user-attachments/assets/4d9dfcd5-903f-49f8-a012-0e18158faa54" />

 and here the `Grades_sort(students)`  and `save_students(students, filename)` were tested showing that it correctly ordered the students according to their average grade and then ALL of the students were saved to the file
`

## Testing

Run the tests with:

```bash
python3 -m unittest main.py
```

| #   | Test case                             | Expected result                                                                   |
| --- | ------------------------------------- | --------------------------------------------------------------------------------- |
| 1   | Student with valid grades             | The correct average is calculated                                                 |
| 2   | Invalid grades (below 0 or above 100) | The grade is rejected                                                             |
| 3   | Student with no grades                | Handled correctly with no crash (for example, an average of 0 or a clear message) |
| 4   | File containing student information   | Records are read correctly                                                        |
| 5   | Missing file                          | The program does not crash and shows a clear message                              |

**Results:** **[ "All 5 tests passed"]**

<img width="1119" height="942" alt="image" src="https://github.com/user-attachments/assets/09d4cd84-c219-4cb4-93b4-8b7d4638c320" />


## Deployment on Raspberry Pi

These steps take a fresh Raspberry Pi to a working application.

1. **Prepare the Pi.** Power it on, connect to the network, and open a terminal (or connect through SSH: `ssh pi@<ip-address>`).

2. **Check Python and Git.**
   
   ```bash
   python3 --version
   git --version
   ```
   
   If Git is missing: `sudo apt update && sudo apt install git -y`

3. **Get the code.**
   
   ```bash
   git clone https://github.com/[Aya Abdelhady]/[Milestones].git
   cd [Milestones]
   ```

4. **Install dependencies** (this step can be skipped if none).
   
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application.**
   
   ```bash
   python3 main.py
   ```

6. **Verify that it works.** Check each of these:
   
   - Add a student
   - Enter grades
   - Save records
   - Close and reopen the program, then retrieve records

7. **Run the tests on the Pi.**
   
   ```bash
   python3 -m unittest main.py
   ```


## Development Process (Version Control)

The project was developed in milestones, and the code was committed to GitHub as 2 important files ; the first one is main.py that holds all the code of the program and student test file to test all the 5 tests as previously mentioned and all the milestones code seperately after they have been reviewed and errors were corrected. The commit history shows how the system was built step by step.

## Declaration of AI Use

I declare that Generative AI was used to support [state purpose,and to state what the exact steps to be applied on a real Raspberry Pi as Linux online simulator was used instead of a real RasPberry, to ensure the code logic is proper and to better enhance the formatting of the README file ]. The use of AI-generated content did not exceed 40% of the submitted work. I have independently reviewed and verified all technical content, sources, references, calculations, engineering decisions, and submitted work.
