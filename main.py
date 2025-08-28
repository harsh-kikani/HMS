import json
import os

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Patient(Person):
    def __init__(self, name, age, patient_id):
        super().__init__(name, age)
        self.patient_id = patient_id

class Doctor(Person):
    def __init__(self, name, age, specialty, doctor_id):
        super().__init__(name, age)
        self.specialty = specialty
        self.doctor_id = doctor_id
        
Patients = []
doctors = []
appointments = []
DATA_FILE = "Hospital_management_data.json"

def save_data():
    data = {
        "patient" : [p.__dict__ for p in Patients],
        "doctor" : [d.__dict__ for d in doctors]
        "appointment" : appointments 
    }
    with open(DATA_FILE, "w") as f:
        json.dump(data, f ,indent=4 )
    print("Data save successfully")
    
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            patients = [Patient(**p) for p in data.get("patients", [])]
            doctors = [Doctor(**d) for d in data.get("doctors", [])]
            appointments = data.get("appointments", [])
            

def add_patient():
    name = input("Enter patient name: ")
    age = int(input("Enter age: "))
    pid = input("Enter patient ID: ")
    patients.append(Patient(name, age, pid))
    print("Patient added!")

def add_doctor():
    name = input("Enter doctor name: ")
    age = int(input("Enter age: "))
    specialty = input("Enter specialty: ")
    did = input("Enter doctor ID: ")
    doctors.append(Doctor(name, age, specialty, did))
    print("Doctor added!")

def schedule_appointment():
    pid = input("Enter pat")
    
   
        
        