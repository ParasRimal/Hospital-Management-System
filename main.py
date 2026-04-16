from admin import Admin
from doctor import Doctor
from patient import Patient



def main():
    admin = Admin('admin', '123', 'B1 1AB')
    while not admin.login():
        print("Incorrect username or password. Try again.")

    admin.load_patients()
    
    while True:
        print("Choose the operation:")
        print("1- Doctor Management")
        print("2- Patient Management")
        print("3- View List of Patients Grouped by Family")
        print("4- View Discharged Patients")
        print("5- Update Admin Details")
        print("6- Management Report")
        print("7- Exit")
        choice = input("Choose option: ")

        if choice == '1':
            admin.doctor_management(admin.doctors)
        elif choice == '2':
            patient_management(admin)
        elif choice == '3':   
            admin.view_patients_grouped_by_family()    
        elif choice == '4':
            print('------Discharged Patients------')
            print("ID|      Discharged Patient       |         Doctor's name        | Age |   Contact     | Postcode |        Address     |    symptoms        | family id| appointment date")
            print("-" * 165)
            admin.view(admin.discharged_patients)
        elif choice == '5':
            admin.update_details()
        elif choice == '6':
            admin.generate_management_report()    
        elif choice == '7':
            print("Exiting the system....Goodbye...")
            break
        else:
            print("Invalid option. Try again.")

def patient_management(admin):
    print("1- Add New Patient")
    print("2- View Patients")
    print("3- Assign Doctor to Patient")
    print("4- Discharge Patient")
    print("5- save patient data")
    print("6- load patient data")
    print("7- Relocate patient")
    choice = input("Choose option: ")

    if choice == '1':
        add_new_patient(admin)
    elif choice == '2':
        admin.view_patients()
    elif choice == '3':
        admin.assign_doctor_to_patient()
    elif choice == '4':
        admin.discharge_patient()
    elif choice == '5':
        admin.save_patients()
    elif choice == '6':
        admin.load_patients()        
    elif choice == '7':
        admin.relocate_patient()    

        

def add_new_patient(admin):
    print("-----Add New Patient-----")
    first_name = input("Enter first name: ")
    surname = input("Enter surname: ")
    age = input("Enter age: ")
    contact = input("Enter mobile number: ")
    postcode = input("Enter postcode: ")
    address = input("Enter address: ")
    symptoms = input("Enter symptoms: ")
    family_id = input("Enter family ID (in the format ...fam1): ")
    appointment_date = input("Enput appointment date (DD/MM/YYYY): ")
    new_patient = Patient(len(admin.patients) + 1, first_name, surname, age, contact, postcode, address, symptoms, family_id, appointment_date)
    new_patient.id = len(admin.patients) + 1
    admin.patients.append(new_patient)
    print(f"{new_patient.full_name()} added successfully with ID {new_patient.id}.")
    

if __name__ == '__main__':
    main()