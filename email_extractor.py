"""
Email Extractor Automation Script
CodeAlpha Python Internship - Task 3: Task Automation with Python Scripts

Reads email addresses from a text file, extracts them using regex,
removes duplicates, saves unique emails to an output file, and displays a summary.
"""

import re

# File paths for input and output
INPUT_FILE = "sample_input.txt"
OUTPUT_FILE = "extracted_emails.txt"

# Regular expression pattern to match email addresses
EMAIL_PATTERN = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"


def read_input_file(file_path):
    """
    Read and return the full text content from the input file.
    """
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def extract_emails(text):
    """
    Find all email addresses in the given text using regular expressions.
    Returns a list of all matches found (may include duplicates).
    """
    return re.findall(EMAIL_PATTERN, text)


def remove_duplicates(emails):
    """
    Remove duplicate email addresses while preserving the order of first appearance.
    Returns a list of unique emails.
    """
    seen = set()
    unique_emails = []

    for email in emails:
        if email not in seen:
            seen.add(email)
            unique_emails.append(email)

    return unique_emails


def save_emails(emails, file_path):
    """
    Save the list of unique emails to the output file, one email per line.
    """
    with open(file_path, "w", encoding="utf-8") as file:
        for email in emails:
            file.write(email + "\n")


def display_emails(emails):
    """
    Print all extracted unique email addresses to the screen.
    """
    print("\n--- Extracted Emails ---")
    for index, email in enumerate(emails, start=1):
        print(f"{index}. {email}")


def display_summary(total_found, unique_saved, output_file):
    """
    Print a summary showing total emails found, unique emails saved,
    and the name of the output file.
    """
    print("\n--- Extraction Summary ---")
    print(f"Total emails found   : {total_found}")
    print(f"Unique emails saved  : {unique_saved}")
    print(f"Output file name     : {output_file}")


def main():
    """
    Main function that runs the complete email extraction workflow.
    """
    # Step 1: Read the input text file
    print(f"Reading input file: {INPUT_FILE}")
    text = read_input_file(INPUT_FILE)

    # Step 2: Extract all email addresses using regex
    all_emails = extract_emails(text)

    # Step 3: Check if any emails were found
    if not all_emails:
        print("\nNo email addresses found in the input file.")
        return

    # Step 4: Remove duplicate emails
    unique_emails = remove_duplicates(all_emails)

    # Step 5: Save unique emails to the output file
    save_emails(unique_emails, OUTPUT_FILE)

    # Step 6: Display extracted emails on screen
    display_emails(unique_emails)

    # Step 7: Display extraction summary
    display_summary(
        total_found=len(all_emails),
        unique_saved=len(unique_emails),
        output_file=OUTPUT_FILE,
    )

    print("\nEmail extraction completed successfully!")


# Run the program when this script is executed directly
if __name__ == "__main__":
    main()
