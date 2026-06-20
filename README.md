# Email Extractor Automation Script

A beginner-friendly Python script that reads a text file, extracts email addresses using Regular Expressions, removes duplicates, and saves the results to a separate output file.

---

## 1. Internship Task Information

| Detail | Description |
|--------|-------------|
| **Program** | CodeAlpha Python Internship |
| **Task** | Task 3: Task Automation with Python Scripts |
| **Project** | Email Extractor Automation Script |
| **Goal** | Automate the process of extracting email addresses from a text file and saving them to an output file |

This project demonstrates practical task automation using Python — a core skill for scripting repetitive data-processing workflows.

---

## 2. Project Overview

The **Email Extractor** reads plain text from an input file (`sample_input.txt`), scans the content for valid email addresses using a Regular Expression pattern, and collects every match it finds.

Duplicate addresses are automatically removed while preserving the order of first appearance. The unique emails are then saved to `extracted_emails.txt` and displayed on screen along with a summary of the extraction results.

The script is structured using modular functions, making the code easy to read, test, and extend.

---

## 3. Features

### Core Features
- Read email data from a text file
- Extract all email addresses using Regular Expressions (`re` module)
- Save extracted emails to a separate output file
- Display extracted emails on screen

### Extra Features
- Automatically remove duplicate email addresses
- Count total emails found (including duplicates)
- Count unique emails saved
- Display a clear extraction summary
- Handle cases where no emails are found in the input file

---

## 4. Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3** | Programming language |
| **`re` module** | Regular Expression pattern matching for email extraction |
| **File I/O** | Reading input and writing output text files |
| **`set`** | Efficient duplicate detection |
| **Functions** | Modular, reusable code structure |

> **Note:** This project uses **only Python standard library modules** — no external packages are required.

---

## 5. Project Structure

```
CodeAlpha_EmailExtractor/
│
├── email_extractor.py      # Main Python script
├── sample_input.txt        # Input file containing email data
├── extracted_emails.txt    # Output file with unique emails (generated)
├── requirements.txt        # Project requirements and specifications
├── flow.txt                # Workflow diagram for the script
└── Readme.md               # Project documentation (this file)
```

---

## 6. How to Run

### Prerequisites
- Python 3.6 or higher installed on your system
- No additional packages need to be installed

### Steps

1. **Clone or download** this project to your local machine.

2. **Open a terminal** and navigate to the project folder:

   ```bash
   cd CodeAlpha_EmailExtractor
   ```

3. **Run the script:**

   ```bash
   python email_extractor.py
   ```

4. **Check the results:**
   - View the extracted emails printed in the terminal
   - Open `extracted_emails.txt` to see the saved unique emails

### Customizing Input

To use your own data, replace the contents of `sample_input.txt` with your text (including any email addresses you want to extract), then run the script again.

---

## 7. Example Input

The file `sample_input.txt` contains the following text:

```
Contact us:

john@gmail.com
admin@yahoo.com
john@gmail.com

support@microsoft.com

For business:
sales@amazon.com

For jobs:
hr@google.com

For support:
support@microsoft.com
```

This sample includes **7 email entries** with **2 duplicates** (`john@gmail.com` and `support@microsoft.com` each appear twice).

---

## 8. Example Output

### Terminal Output

```
Reading input file: sample_input.txt

--- Extracted Emails ---
1. john@gmail.com
2. admin@yahoo.com
3. support@microsoft.com
4. sales@amazon.com
5. hr@google.com

--- Extraction Summary ---
Total emails found   : 7
Unique emails saved  : 5
Output file name     : extracted_emails.txt

Email extraction completed successfully!
```

### Output File (`extracted_emails.txt`)

```
john@gmail.com
admin@yahoo.com
support@microsoft.com
sales@amazon.com
hr@google.com
```

---

## 9. Learning Outcomes

By completing this project, you will gain hands-on experience with:

| Concept | What You Learn |
|---------|----------------|
| **Regular Expressions** | How to define and use regex patterns to find structured data (emails) in unstructured text |
| **File Handling** | Reading from and writing to text files using Python's built-in `open()` function |
| **Sets** | Using sets for fast duplicate detection and removal |
| **Functions** | Breaking a program into small, reusable, well-named functions |
| **String Processing** | Working with text data — searching, filtering, and formatting |
| **Task Automation** | Automating a repetitive data extraction task with a single script |
| **Program Flow** | Designing a clear step-by-step workflow (read → extract → deduplicate → save → display) |

These skills form a solid foundation for building more advanced automation scripts in Python.

---

## Author

Om Gupta

Created as part of the CodeAlpha Python Programming Internship.
