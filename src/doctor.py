doctor = [
    {
        "name": "Dr. John Smith",
        "specialization": "Cardiologist",
        "availability": ["Monday to Friday 10am-2pm"],
        "appointments": 6
    },
    {
        "name": "Dr. Emily Davis",
        "specialization": "Dermatologist",
        "availability": ["Tuesday to Saturday 9am-12pm"],
        "appointments": 4
    },
    {
        "name": "Dr. Michael Brown",
        "specialization": "Pediatrician",
        "availability": ["Monday to Friday 11am-3pm"],
        "appointments": 5
    }
]

def get_all_doctor():
    return doctor

def add_doctor(d_name, d_specialization, d_availability, d_appointments):
    doctor.append({
        'name': d_name,
        'specialization': d_specialization,
        'availability': d_availability,
        'appointments': int(d_appointments)
    })
    return "Doctor added successfully"

def get_doctor_by_name(name):
    for doc in doctor:
        if doc['name'] == name:
            return doc
    return None

def update_doctor_availability(name, new_availability):
    for doc in doctor:
        if doc['name'] == name:
            doc['availability'] = new_availability
            return "Doctor availability updated successfully"
    return "Doctor not found"

def delete_doctor(name):
    for doc in doctor:
        if doc['name'] == name:
            doctor.remove(doc)
            return "Doctor deleted successfully"
    return "Doctor not found"

def get_doctor_appointments(name):
    for doc in doctor:
        if doc['name'] == name:
            return doc['appointments']
    return "Doctor not found"

def increment_doctor_appointments(name):
    for doc in doctor:
        if doc['name'] == name:
            doc['appointments'] += 1
            return "Doctor appointments incremented successfully"
    return "Doctor not found"

def decrement_doctor_appointments(name):
    for doc in doctor:
        if doc['name'] == name:
            if doc['appointments'] > 0:
                doc['appointments'] -= 1
                return "Doctor appointments decremented successfully"
            else:
                return "Doctor has no appointments to decrement"
    return "Doctor not found"

def get_doctor_availability(name):
    for doc in doctor:
        if doc['name'] == name:
            return doc['availability']
    return "Doctor not found"

def check_doctor_availability(name, day, time):
    for doc in doctor:
        if doc['name'] == name:
            for slot in doc['availability']:
                if day.lower() in slot.lower() and time in slot:
                    return True
            return False
    return "Doctor not found"