import csv
import json
import os
import logging
from datetime import datetime

logging.basicConfig(
    filename='student_system.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
class StudentNotFoundError(Exception):
    pass

class DuplicateStudentError(Exception):
    pass

CSV_FILE = 'students.csv'
JSON_FILE = 'students.json'

def load_students():
    students = {}
    try:
        with open(CSV_FILE, mode='r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                reg = row['reg_number']
                students[reg] = {
                    'basic': {
                        'reg_number': reg,
                        'name': row['name'],
                        'dob': row['dob'],
                        'gender': row['gender']
                    },
                    'extra': {}
                }
    except FileNotFoundError:
        logging.warning(f"{CSV_FILE} not found. Starting with empty student list.")
    except Exception as e:
        logging.error(f"Error loading CSV: {e}")
        print("Error loading student data. Please check the log.")

    try:
        with open(JSON_FILE, mode='r', encoding='utf-8') as jsonfile:
            extra_data = json.load(jsonfile)
            for reg, extra in extra_data.items():
                if reg in students:
                    students[reg]['extra'] = extra
                else:
                    students[reg] = {
                        'basic': {'reg_number': reg, 'name': 'Unknown', 'dob': 'Unknown', 'gender': 'Unknown'},
                        'extra': extra
                    }
    except FileNotFoundError:
        logging.warning(f"{JSON_FILE} not found. Starting with empty extra details.")
    except Exception as e:
        logging.error(f"Error loading JSON: {e}")
        print("Error loading extra details. Please check the log.")

    return students


def save_students(students):
    try:
        with open(CSV_FILE, mode='w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['reg_number', 'name', 'dob', 'gender']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for reg, data in students.items():
                writer.writerow(data['basic'])
        logging.info(f"CSV file {CSV_FILE} saved successfully.")
    except Exception as e:
        logging.error(f"Error saving CSV: {e}")
        print("Error saving basic data. Check log.")

    try:
        extra_dict = {reg: data['extra'] for reg, data in students.items()}
        with open(JSON_FILE, mode='w', encoding='utf-8') as jsonfile:
            json.dump(extra_dict, jsonfile, indent=4)
        logging.info(f"JSON file {JSON_FILE} saved successfully.")
    except Exception as e:
        logging.error(f"Error saving JSON: {e}")
        print("Error saving extra details. Check log.")


def validate_reg_number(reg, students):
    if not reg.strip():
        raise ValueError("Registration number cannot be empty.")
    if reg in students:
        raise DuplicateStudentError(f"Student with reg number {reg} already exists.")
    return reg


def validate_name(name):
    if not name.strip() or not all(c.isalpha() or c.isspace() for c in name):
        raise ValueError("Name must contain only letters and spaces.")
    return name.strip()


def validate_dob(dob):
    try:
        datetime.strptime(dob, '%Y-%m-%d')
    except ValueError:
        raise ValueError("Date of birth must be in YYYY-MM-DD format.")
    return dob


def validate_gender(gender):
    gender = gender.strip().upper()
    if gender not in ('M', 'F', 'OTHER'):
        raise ValueError("Gender must be M, F, or OTHER.")
    return gender


def validate_phone(phone):
    if not phone.strip():
        return phone.strip()  
    if not phone.replace('+', '').isdigit():
        raise ValueError("Phone number must contain only digits (and optional '+').")
    return phone.strip()


def validate_email(email):
    if '@' not in email or '.' not in email:
        raise ValueError("Invalid email format. Must contain '@' and '.'.")
    return email.strip()

def add_student(students):
    print("\n--- Add New Student ---")
    try:
        reg = input("Registration Number: ").strip()
        reg = validate_reg_number(reg, students)

        name = input("Full Name: ")
        name = validate_name(name)

        dob = input("Date of Birth (YYYY-MM-DD): ")
        dob = validate_dob(dob)

        gender = input("Gender (M/F/OTHER): ")
        gender = validate_gender(gender)

        address = input("Address: ").strip()
        phone = input("Phone Number: ")
        phone = validate_phone(phone)
        program = input("Program of Study: ").strip()

        students[reg] = {
            'basic': {
                'reg_number': reg,
                'name': name,
                'dob': dob,
                'gender': gender
            },
            'extra': {
                'address': address,
                'phone': phone,
                'program': program
            }
        }

        save_students(students)
        logging.info(f"Added new student: {reg} - {name}")
        print(f"Student {name} ({reg}) added successfully.")

    except (DuplicateStudentError, ValueError) as e:
        logging.error(f"Add student failed: {e}")
        print(f"Error: {e}")
    except Exception as e:
        logging.error(f"Unexpected error in add_student: {e}")
        print("An unexpected error occurred. Check log.")
    finally:
        input("Press Enter to continue...")


def view_all_students(students):
    if not students:
        print("\nNo student records found.")
        input("Press Enter to continue...")
        return

    print("\n--- All Students ---")
    for reg, data in students.items():
        basic = data['basic']
        extra = data['extra']
        print(f"\nReg: {reg}")
        print(f"Name: {basic['name']}")
        print(f"DOB: {basic['dob']}")
        print(f"Gender: {basic['gender']}")
        if extra:
            print(f"Address: {extra.get('address', 'N/A')}")
            print(f"Phone: {extra.get('phone', 'N/A')}")
            print(f"Program: {extra.get('program', 'N/A')}")
        else:
            print("No additional details available.")
        print("-" * 30)
    input("Press Enter to continue...")


def search_student(students):
    print("\n::::::Search Student::::::")
    reg = input("Enter Registration Number: ").strip()
    try:
        if reg not in students:
            raise StudentNotFoundError(f"No student found with reg number {reg}")

        data = students[reg]
        basic = data['basic']
        extra = data['extra']
        print(f"\nStudent found:")
        print(f"Reg: {basic['reg_number']}")
        print(f"Name: {basic['name']}")
        print(f"DOB: {basic['dob']}")
        print(f"Gender: {basic['gender']}")
        if extra:
            print(f"Address: {extra.get('address', 'N/A')}")
            print(f"Phone: {extra.get('phone', 'N/A')}")
            print(f"Program: {extra.get('program', 'N/A')}")
        else:
            print("No additional details available.")
        logging.info(f"Searched for student: {reg}")

    except StudentNotFoundError as e:
        logging.warning(f"Search failed: {e}")
        print(f"Error: {e}")
    except Exception as e:
        logging.error(f"Unexpected error in search: {e}")
        print("An unexpected error occurred. Check log.")
    finally:
        input("Press Enter to continue...")


def update_student(students):
    print("\n--- Update Student ---")
    reg = input("Enter Registration Number of student to update: ").strip()
    try:
        if reg not in students:
            raise StudentNotFoundError(f"No student found with reg number {reg}")

        data = students[reg]
        basic = data['basic']
        extra = data['extra']

        print(f"Updating details for {basic['name']} ({reg})")
        print("Leave blank to keep current value.")

        new_name = input(f"Name ({basic['name']}): ").strip()
        if new_name:
            basic['name'] = validate_name(new_name)

        new_dob = input(f"DOB ({basic['dob']}): ").strip()
        if new_dob:
            basic['dob'] = validate_dob(new_dob)

        new_gender = input(f"Gender ({basic['gender']}): ").strip()
        if new_gender:
            basic['gender'] = validate_gender(new_gender)

        new_address = input(f"Address ({extra.get('address', 'N/A')}): ").strip()
        if new_address:
            extra['address'] = new_address

        new_phone = input(f"Phone ({extra.get('phone', 'N/A')}): ").strip()
        if new_phone:
            extra['phone'] = validate_phone(new_phone)

        new_program = input(f"Program ({extra.get('program', 'N/A')}): ").strip()
        if new_program:
            extra['program'] = new_program

        save_students(students)
        logging.info(f"Updated student: {reg}")
        print("Student details updated successfully.")

    except (StudentNotFoundError, ValueError) as e:
        logging.error(f"Update failed: {e}")
        print(f"Error: {e}")
    except Exception as e:
        logging.error(f"Unexpected error in update: {e}")
        print("An unexpected error occurred. Check log.")
    finally:
        input("Press Enter to continue...")

def delete_student(students):
    print("\n::::::: Delete Student :::::::")
    reg = input("Enter Registration Number of student to delete: ").strip()
    try:
        if reg not in students:
            raise StudentNotFoundError(f"No student found with reg number {reg}")

        confirm = input(f"Are you sure you want to delete {students[reg]['basic']['name']} ({reg})? (y/n): ").strip().lower()
        if confirm != 'y':
            print("Deletion cancelled.")
            logging.info(f"Deletion cancelled for {reg}")
            return

        del students[reg]
        save_students(students)
        logging.info(f"Deleted student: {reg}")
        print(f"Student {reg} has been deleted successfully.")

    except StudentNotFoundError as e:
        logging.warning(f"Failed to delete: {e}")
        print(f"Error: {e}")
    except Exception as e:
        logging.error(f"Unexpected error in delete: {e}")
        print("An unexpected error occurred. Check log.")
    finally:
        input("Press Enter to continue...")

def main_menu():
    students = load_students()
    logging.info("Application started.")

    while True:
        print("\n" + "=" * 50)
        print("          STUDENT RECORD MANAGEMENT SYSTEM")
        print("=" * 50)
        print("1. Add New Student")
        print("2. View All Students")
        print("3. Search Student by Registration Number")
        print("4. Update Student Details")
        print("5. Delete Student Record")
        print("6. Exit")
        print(":" * 50)

        choice = input("Enter your choice (1-6): ").strip()
        if choice == '1':
            add_student(students)
        elif choice == '2':
            view_all_students(students)
        elif choice == '3':
            search_student(students)
        elif choice == '4':
            update_student(students)
        elif choice == '5':
            delete_student(students)
        elif choice == '6':
            print("Exiting application. Goodbye!")
            logging.info("Application ended.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
            logging.warning(f"Invalid menu choice: {choice}")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main_menu()