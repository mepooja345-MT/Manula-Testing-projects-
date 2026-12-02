# Automation Testing Project – SkillGun (POM Framework)

## Project Overview
This project automates the SkillGun student training and placement portal using **Python**, **Selenium WebDriver** and **Pytest**, following the **Page Object Model (POM)** design pattern.

Each portal feature has its own page class that holds its locators and actions. The test file calls these page classes, so the test code stays separate from the page details.

The project contains **19 test cases**. Each test opens a feature of the portal and verifies that the correct page is displayed.

## Technologies Used
- Python
- Selenium WebDriver
- Pytest
- seleniumpagefactory

## Project Structure

```text
Automation project_POM/
│
├── src/
│   └── pages/
│       ├── AppliedDrives.py
│       ├── attendance.py
│       ├── attended_drives.py
│       ├── course_materials.py
│       ├── Interview.py
│       ├── mock_interview_tips.py
│       ├── model_resume.py
│       ├── placements.py
│       ├── profile_settings.py
│       ├── QR_code.py
│       ├── Refer_friend.py
│       ├── Schedule_Test.py
│       ├── self_intoduction.py
│       ├── skillgunMain.py
│       ├── software_installation.py
│       └── upload_test_papers.py
│
├── test/
│   └── test_testcases.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Features Covered (19 Test Cases)
- Login
- Profile Settings, Edit Contact Details, Edit Educational Details, Update Resume
- New Placement Drive, Applied Drives
- Interview Schedule, Attended Drives
- Course Material, Attendance, QR Code
- Self Introduction, Refer a Friend, Model Resume, Mock Interview Tips
- Schedule Test, Software Installation, Upload Test Papers

## Framework
Page Object Model (POM): page classes in `src/pages/` and test cases in `test/`.

## Execution
1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

2. Run the tests from the project folder:

```bash
python -m pytest test/test_testcases.py -v
```

Notes:
- Google Chrome is required.
- The tests run in order and share one browser session, starting with the login test.
- The CAPTCHA is entered manually while the login test waits.

## Author
Poojitha Bathala