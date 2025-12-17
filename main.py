from src.doctor import add_doctor, get_all_doctor, get_doctor_by_name, update_doctor_availability, delete_doctor, get_doctor_appointments, increment_doctor_appointments, decrement_doctor_appointments, get_doctor_availability, check_doctor_availability
from src.patient import add_patient, get_all_patient, get_patient_history, add_patient_appointment, remove_patient_appointment
from src.appointment import add_appointment, get_all_appointment, get_daily_appointments, get_appointments_by_doctor, cancel_appointment


def main():
    while True:
        print('\n' + '='*50)
        print("HOSPITAL MANAGEMENT SYSTEM")
        print('='*50)
        print('''
        1. Add Doctor
        2. Register Patient
        3. Book Appointment
        4. Cancel Appointment
        5. View Doctors Schedule
        6. View Patient History
        7. Generate Daily Appointment List
        8. Check Doctor Availability
        9. View All Appointments
        10. Exit
        ''')
        
        choice = input("Enter your choice (1-10): ").strip()
        
        if choice == '1':
            print("\n--- Add New Doctor ---")
            a = input('Enter doctor name: ')
            b = input('Enter specialization: ')
            c = input('Enter availability (e.g., ["Monday to Friday 10am-2pm"]): ')
            d = input('Enter initial appointments count: ')
            s = add_doctor(a, b, c, d)
            print(f"\n✓ {s}")
            
        elif choice == '2':
            print("\n--- Register New Patient ---")
            patient_id = input("Enter patient ID: ")
            name = input("Enter patient name: ")
            age = input("Enter patient age: ")
            gender = input("Enter patient gender: ")
            contact = input("Enter patient contact: ")
            p = add_patient(patient_id, name, age, gender, contact)
            print(f"\n✓ {p}")
            
        elif choice == '3':
            print("\n--- Book Appointment ---")
            patient_reg = input("Enter patient registration ID: ")
            doctor_name = input("Enter doctor's name: ")                    
            appointment_time = input("Enter appointment time (YYYY-MM-DD HH:MM): ")
            
            # Check doctor availability
            day = input("Enter day of appointment (e.g., Monday): ")
            time = input("Enter time (e.g., 10:00): ")
            availability_check = check_doctor_availability(doctor_name, day, time)
            
            if availability_check == True:
                # Add appointment
                result = add_appointment(patient_reg, doctor_name, appointment_time)
                print(f"\n✓ {result}")
                
                # Increment doctor appointments
                inc_result = increment_doctor_appointments(doctor_name)
                print(f"✓ {inc_result}")
                
                # Add to patient history
                hist_result = add_patient_appointment(patient_reg, appointment_time)
                print(f"✓ {hist_result}")
                
            elif availability_check == False:
                print("\n✗ Doctor is not available at the requested time")
            else:
                print(f"\n✗ {availability_check}")
                
        elif choice == '4':
            print("\n--- Cancel Appointment ---")
            patient_reg = input("Enter patient registration ID: ")
            doctor_name = input("Enter doctor's name: ")                    
            appointment_time = input("Enter appointment time to cancel: ")
            
            # Cancel appointment
            cancel_result = cancel_appointment(patient_reg, doctor_name, appointment_time)
            print(f"\n✓ {cancel_result}")
            
            # Decrement doctor appointments if successful
            if "cancelled successfully" in cancel_result.lower():
                dec_result = decrement_doctor_appointments(doctor_name)
                print(f"✓ {dec_result}")
                
                # Remove from patient history
                remove_result = remove_patient_appointment(patient_reg, appointment_time)
                print(f"✓ {remove_result}")
                
        elif choice == '5':
            print("\n--- Doctors Schedule ---")
            doctors = get_all_doctor()
            if doctors:
                for doc in doctors:
                    print(f"\nDoctor: {doc['name']}")
                    print(f"Specialization: {doc['specialization']}")
                    print(f"Availability: {doc['availability']}")
                    print(f"Current Appointments: {doc['appointments']}")
                    print("-" * 40)
            else:
                print("No doctors found")
                
        elif choice == '6':
            print("\n--- Patient History ---")
            patient_id = input("Enter patient ID: ")
            history = get_patient_history(patient_id)
            
            if history:
                print(f"\nPatient History for ID: {patient_id}")
                print("-" * 40)
                if isinstance(history, list):
                    if history:
                        for i, appt in enumerate(history, 1):
                            print(f"{i}. {appt}")
                    else:
                        print("No appointments found for this patient")
                else:
                    print(history)
            else:
                print(f"No history found for patient {patient_id}")
                
        elif choice == '7':
            print("\n--- Daily Appointment List ---")
            date = input("Enter date (YYYY-MM-DD): ")
            daily_appts = get_daily_appointments(date)
            
            if daily_appts:
                print(f"\nDaily Appointments for {date}:")
                print("-" * 60)
                for appt in daily_appts:
                    print(f"ID: {appt['appointment_id']}")
                    print(f"Patient: {appt['patient_id']}")
                    print(f"Doctor: {appt['doctor_name']}")
                    print(f"Time: {appt['appointment_time']}")
                    print(f"Status: {appt['status']}")
                    print("-" * 30)
            else:
                print(f"No appointments found for {date}")
                
        elif choice == '8':
            print("\n--- Check Doctor Availability ---")
            doctor_name = input("Enter doctor's name: ")
            day = input("Enter day to check (e.g., Monday): ")
            time = input("Enter time to check (e.g., 10:00): ")
            
            availability = check_doctor_availability(doctor_name, day, time)
            
            if availability == True:
                print(f"\n✓ Dr. {doctor_name} is available on {day} at {time}")
            elif availability == False:
                print(f"\n✗ Dr. {doctor_name} is NOT available on {day} at {time}")
            else:
                print(f"\n✗ {availability}")
                
        elif choice == '9':
            print("\n--- All Appointments ---")
            appointments = get_all_appointment()
            if appointments:
                for appt in appointments:
                    print(f"\nID: {appt['appointment_id']}")
                    print(f"Patient: {appt['patient_id']}")
                    print(f"Doctor: {appt['doctor_name']}")
                    print(f"Time: {appt['appointment_time']}")
                    print(f"Status: {appt['status']}")
                    print("-" * 40)
                print(f"\nTotal Appointments: {len(appointments)}")
            else:
                print("No appointments found")
                
        elif choice == '10':
            print("\n" + "="*50)
            print("Thank you for using the Hospital Management System!")
            print("Goodbye!")
            print("="*50)
            break
            
        else:
            print("\n✗ Invalid choice. Please enter a number between 1-10.")


if __name__ == '__main__':
    main()