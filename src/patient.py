patient = [
    {
        "patient_id": "P001",
        "name": "John Doe",
        "age": 35,
        "gender": "Male",
        "contact": "1234567890",
        "appointments": ["2024-01-15 10:00", "2024-01-20 11:00"]
    },
    {
        "patient_id": "P002",
        "name": "Jane Smith",
        "age": 28,
        "gender": "Female",
        "contact": "9876543210",
        "appointments": ["2024-01-18 09:00"]
    },
    {
        "patient_id": "P003",
        "name": "Bob Johnson",
        "age": 45,
        "gender": "Male",
        "contact": "5555555555",
        "appointments": ["2024-01-22 14:00", "2024-01-25 10:30"]
    }
]

def get_all_patient():
    return patient

def add_patient(patient_id, name, age, gender, contact):
    patient.append({
        'patient_id': patient_id,
        'name': name,
        'age': int(age),
        'gender': gender,
        'contact': contact,
        'appointments': []
    })
    return "Patient added successfully"

def get_patient_history(patient_id):
    for pat in patient:
        if pat['patient_id'] == patient_id:
            return pat['appointments']
    return "Patient not found"

def add_patient_appointment(patient_id, appointment_time):
    for pat in patient:
        if pat['patient_id'] == patient_id:
            pat['appointments'].append(appointment_time)
            return "Appointment added to patient history"
    return "Patient not found"

def remove_patient_appointment(patient_id, appointment_time):
    for pat in patient:
        if pat['patient_id'] == patient_id:
            if appointment_time in pat['appointments']:
                pat['appointments'].remove(appointment_time)
                return "Appointment removed from patient history"
            else:
                return "Appointment not found in patient history"
    return "Patient not found"