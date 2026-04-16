from doctor import Doctor
from patient import Patient
from collections import defaultdict, Counter
import json
from datetime import datetime

class Admin:
    """A class that deals with the Admin operations"""

    def __init__(self, username, password, address=''):
        self.__username = username
        self.__password = password
        self.address = address
        self.doctors = [
            Doctor(' ','John', 'Smith', 'Internal Med.'),
            Doctor(' ','Jane', 'Doe', 'Pediatrics'),
            Doctor(' ','Alice', 'Brown', 'Cardiology')
        ]
        self.patients = self.load_patients()
        self.discharged_patients = [
            Patient(' ','Lucy', 'Gray', 30, '07555551234', 'L2 3AB', 'Discharged Address 1', 'common cold', 'fam3', '02/01/2025')
        ]

    def save_patients(self):
        """Saves patient data to a file."""
        with open("patient.json", "w") as file: 
            json.dump([patient.to_dict() for patient in self.patients], file)
            print('Saved successfully.')
    
    def load_patients(self):
        """Loads patient data from a file."""
        try:
            with open("patient.json", "r") as file: 
                patient_data = json.load(file)
                return [Patient.from_dict(data) for data in patient_data]
        except (FileNotFoundError, json.JSONDecodeError):
            return []


    def view(self, a_list):
        for idx, item in enumerate(a_list, start = 1):
            print(f'{idx} | {item}')

    def view_patients(self):
        """Displays all patients in a structured format"""
        print("\n----- List of Patients -----")
        print(f"{'ID':<3}| {'Name':<25}| {'Doctor':<25}| {'Age':<3}| {'Contact':<12}| {'Postcode':<8}| {'Address':<30}| {'symptoms':<30}| {'family_id':<10}|{'appointment_date':<7}")
        print("-" * 155)
        for idx, patient in enumerate(self.patients, start=1):
            doctor = patient.get_doctor()
            doctor_name = doctor.full_name() if isinstance(doctor, Doctor) else "None"

            print(f"{idx:<3}| {patient.full_name():<25}| {doctor_name:<25}| {patient.get_age():<3}| {patient.get_contact():<12}| {patient.get_postcode():<8}| {patient.get_address():<30}| {patient.get_symptoms():<30}| {patient.get_family_id():<10}| {patient.get_appointment_date():<11}")

    def add_patient(self):
        print("-----Add New Patient-----")
        first_name = input("Enter patient's first name: ")
        surname = input("Enter patient's surname: ")
        age = int(input("Enter patient's age: "))
        contact = input("Enter patient's contact number: ")
        postcode = input("Enter patient's postcode: ")
        address = input("Enter patient's address: ")
        symptoms = input("Enter patient's symptoms: ")
        family_id = input("Enter patient's family ID (in the format ...@...): ")
        appointment_date = input("Enter appointment date: ")

        new_patient = Patient(first_name, surname, age, contact, postcode, address, symptoms, family_id, appointment_date)
        self.patients.append(new_patient)
        self.save_patients()
        print(f"Patient {new_patient.full_name()} added successfully!")

    def login(self):
        print("-----Login-----")
        username = input('Enter the username: ')
        password = input('Enter the password: ')

        if username == self.__username and password == self.__password:
            print("Login successful!")
            return self.__username
        else:
            print("Username or password incorrect")

    def update_details(self):
        print('Choose the field to be updated:')
        print('1 - Username')
        print('2 - Password')
        print('3 - Address')
        op = input('Choose option: ')
        if op == '1':
            new_username = input("Enter new username: ")
            self.__username = new_username
            print("Username updated.")
        elif op == '2':
            new_password = input("Enter new password: ")
            self.__password = new_password
            print("Password updated.")
        elif op == '3':
            new_address = input("Enter new address: ")
            self.address = new_address
            print("Address updated.")
        else:
            print("Invalid operation chosen.")

    def assign_doctor_to_patient(self):
        print("-----Assign Doctor to Patient-----")
        self.view_patients()
        patient_id = int(input("Enter the patient ID: ")) - 1
        if 0 <= patient_id < len(self.patients):
            print("-----Doctors Select-----")
            self.view(self.doctors)
            doctor_id = int(input("Enter the doctor ID to assign to patient: ")) - 1
            if 0 <= doctor_id < len(self.doctors):
                self.patients[patient_id].assign_doctor(self.doctors[doctor_id])
                print(f"Doctor {self.doctors[doctor_id].full_name()} assigned to {self.patients[patient_id].full_name()}")
            else:
                print("Invalid doctor ID.")
        else:
            print("Invalid patient ID.")

    def discharge_patient(self):
        print("-----Discharge Patient-----")
        self.view_patients()
        try:
            patient_id = int(input("Enter the patient ID to discharge: ")) - 1
            if 0 <= patient_id < len(self.patients):
                discharged_patient = self.patients.pop(patient_id)
                self.discharged_patients.append(discharged_patient)
                print(f"{discharged_patient.full_name()} has been discharged.")
            else:
                print("ID does not exist. Please try again.")
        except ValueError:
            print("Invalid input.")

    def find_index(self, index, doctors):
        """
        Check that the doctor id exists
        Args:
            index (int): doctor ID
            doctors (list<Doctor>): list of doctors
        Returns:
            bool: True if the index is valid, False otherwise
        """
        if index in range(0, len(doctors)):
            return True
        else:
            return False        

    def get_doctor_details(self):
        """
        Get the details needed to add a doctor
        Returns:
            tuple: first name, surname, speciality
        """
        first_name = input("Enter doctor's first name: ")
        surname = input("Enter doctor's surname: ")
        speciality = input("Enter doctor's speciality: ")
        return first_name, surname, speciality

    def doctor_management(self, doctors):
        """
        A method that deals with registering, viewing, updating, deleting doctors
        Args:
            doctors (list<Doctor>): the list of all the doctors
        """
        print("-----Doctor Management-----")

        print('Choose the operation:')
        print(' 1 - Register')
        print(' 2 - View')
        print(' 3 - Update')
        print(' 4 - Delete')

        op = input("Input: ")

        if op == '1':
            print("-----Register-----")
            first_name, surname, speciality = self.get_doctor_details()

            for doctor in doctors:
                if first_name == doctor.get_first_name() and surname == doctor.get_surname():
                    print('Name already exists.')
                    return

            doctor = Doctor( len(doctors) + 1,first_name, surname, speciality,)
            doctors.append(doctor)
            print('Doctor registered.')

        elif op == '2':
            print("-----List of Doctors-----")
            print('ID|             Name              |  Specilist')
            print("-" * 45)
            self.view(doctors)

        elif op == '3':
            print("-----Update Doctors Details-----")
            self.view(doctors)
            try:
                index = int(input('Enter the ID of the doctor to update: ')) - 1
                if self.find_index(index, doctors):
                    doctor = doctors[index]
                    print("Choose the field to update:")
                    print(" 1 - First Name")
                    print(" 2 - Surname")
                    print(" 3 - Speciality")
                    field = input("Input: ")

                    if field == '1':
                        new_first_name = input("Enter new first name: ")
                        doctor.set_first_name(new_first_name)
                    elif field == '2':
                        new_surname = input("Enter new surname: ")
                        doctor.set_surname(new_surname)
                    elif field == '3':
                        new_speciality = input("Enter new speciality: ")
                        doctor.set_speciality(new_speciality)

                    print("Doctor's details updated.")
                else:
                    print("Doctor not found.")
            except ValueError:
                print("Invalid input.")

        elif op == '4':
            print("-----Delete Doctor-----")
            self.view(doctors)
            try:
                index = int(input('Enter the ID of the doctor to delete: ')) - 1
                if self.find_index(index, doctors):
                    doctors.pop(index)
                    print('Doctor deleted.')
                else:
                    print("Doctor not found.")
            except ValueError:
                print("Invalid input.")

        else:
            print('Invalid operation chosen.') 

    def view_patients_grouped_by_family(self):
        """Displays patients grouped by family ID properly."""
        if not self.patients:
            print("No patients found.")
            return
    
        # Group patients by family ID
        family_dict = defaultdict(list)
        for patient in self.patients:
            family_dict[patient.get_family_id()].append(patient)
    
        print("\n----- List of Patients Grouped by Family -----")
        
        for family_id, patients in family_dict.items():
            print(f"\n*Family ID: {family_id}") 
            print("-" * 130)
            print(f"{'ID':<5}|{'Name':<20}|{'Doctor':<15}|{'Age':<5}|{'Contact':<15}|{'Postcode':<10}|{'Address':<20}|{'Symptoms':<15}|{'appointement_date':<11}")
            print("-" * 130)
    
            for idx, patient in enumerate(patients, start=1):
                doctor = patient.get_doctor()
                doctor_name = doctor.full_name() if isinstance(doctor, Doctor) else "None"
                print(f"{idx:<5}|{patient.full_name():<20}|{doctor_name:<15}|{patient.get_age():<5}|{patient.get_contact():<15}|{patient.get_postcode():<10}|{patient.get_address():<20}|{patient.get_symptoms():<15}|{patient.get_appointment_date():<11}")

    def relocate_patient(self):
        print("-----Relocate Patient-----")
        self.view_patients()
        patient_id = int(input("Enter the patient ID to relocate: ")) - 1
        if 0 <= patient_id < len(self.patients):
            print("-----Doctors Select-----")
            self.view(self.doctors)
            new_doctor_id = int(input("Enter the new doctor ID to assign to the patient: ")) - 1
            if 0 <= new_doctor_id < len(self.doctors):
                self.patients[patient_id].assign_doctor(self.doctors[new_doctor_id])
                print(f"Patient {self.patients[patient_id].full_name()} has been relocated to Doctor {self.doctors[new_doctor_id].full_name()}.")
            else:
                print("Invalid new doctor ID.")
        else:
            print("Invalid patient ID.")

    def generate_management_report(self):
        """Generates and displays the management report."""
        total_doctors = len(self.doctors)
        patients_per_doctor = Counter([patient.get_doctor() for patient in self.patients])
        appointments_per_month = Counter([datetime.strptime(patient.get_appointment_date(), "%d/%m/%Y").strftime("%Y-%m") for patient in self.patients])
        illness_count = Counter([patient.get_symptoms() for patient in self.patients])

        print("\n----- Management Report -----")
        print(f"Total number of doctors: {total_doctors}")
        print("\nTotal number of patients per doctor:")
        for doctor, count in patients_per_doctor.items():
            print(f"{doctor}: {count} patients")
        print("\nTotal number of appointments per month per doctor:")
        for month, count in appointments_per_month.items():
            print(f"{month}: {count} appointments")
        print("\nTotal number of patients based on the illness type:")
        for symptoms, count in illness_count.items():
            print(f"{symptoms}: {count} patients")
       