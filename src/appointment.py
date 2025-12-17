appointment = [
    {
        "appointment_id": "A001",
        "patient_id": "P001",
        "doctor_name": "Dr. John Smith",
        "appointment_time": "2024-01-15 10:00",
        "status": "Confirmed"
    },
    {
        "appointment_id": "A002",
        "patient_id": "P002",
        "doctor_name": "Dr. Emily Davis",
        "appointment_time": "2024-01-18 09:00",
        "status": "Confirmed"
    },
    {
        "appointment_id": "A003",
        "patient_id": "P003",
        "doctor_name": "Dr. Michael Brown",
        "appointment_time": "2024-01-22 14:00",
        "status": "Confirmed"
    },
    {
        "appointment_id": "A004",
        "patient_id": "P001",
        "doctor_name": "Dr. Michael Brown",
        "appointment_time": "2025-12-17 11:00",
        "status": "Confirmed"
    },
    {
        "appointment_id": "A005",
        "patient_id": "P003",
        "doctor_name": "Dr. Emily Davis",
        "appointment_time": "2025-01-26 10:30",
        "status": "Confirmed"
    }
]

def get_all_appointment():
    return appointment

def add_appointment(patient_id, doctor_name, appointment_time):
    appointment_id = "A" + str(len(appointment) + 1).zfill(3)
    appointment.append({
        'appointment_id': appointment_id,
        'patient_id': patient_id,
        'doctor_name': doctor_name,
        'appointment_time': appointment_time,
        'status': 'Confirmed'
    })
    return "Appointment added successfully"

def get_daily_appointments(date):
    daily_appointments = []
    for appt in appointment:
        if appt['appointment_time'].startswith(date):
            daily_appointments.append(appt)
    return daily_appointments

def get_appointments_by_doctor(doctor_name):
    doctor_appointments = []
    for appt in appointment:
        if appt['doctor_name'] == doctor_name:
            doctor_appointments.append(appt)
    return doctor_appointments

def cancel_appointment(patient_id, doctor_name, appointment_time):
    for appt in appointment:
        if (appt['patient_id'] == patient_id and 
            appt['doctor_name'] == doctor_name and 
            appt['appointment_time'] == appointment_time):
            appt['status'] = 'Cancelled'
            return "Appointment cancelled successfully"
    return "Appointment not found"