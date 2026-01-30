# Hospital Appointment & Queue Management System
# Ready-to-run Python script

import datetime

class Patient:
    def __init__(self, name, age, department, emergency=False):
        self.name = name
        self.age = age
        self.department = department
        self.emergency = emergency
        self.token = None
        self.status = "Waiting"
        self.consultation_time = None

class HospitalSystem:
    def __init__(self):
        self.departments = {}
        self.token_counter = {}

    def register_patient(self, name, age, department, emergency=False):
        if department not in self.departments:
            self.departments[department] = []
            self.token_counter[department] = 100

        patient = Patient(name, age, department, emergency)
        if emergency:
            patient.token = f"{department[:1].upper()}-EM{len(self.departments[department])+1}"
            self.departments[department].insert(0, patient)
            patient.consultation_time = "Immediate"
        else:
            self.token_counter[department] += 1
            patient.token = f"{department[:1].upper()}{self.token_counter[department]}"
            patient.consultation_time = (datetime.datetime.now() + datetime.timedelta(minutes=30)).strftime("%H:%M")
            self.departments[department].append(patient)

        print(f"Patient Registered Successfully\nToken Assigned: {patient.token}\n"
              f"Doctor Queue: {department}\nEstimated Consultation Time: {patient.consultation_time}")
        return patient

    def show_queue(self, department):
        if department not in self.departments or not self.departments[department]:
            print("No patients in this department queue.")
            return
        print(f"\nDoctor Queue - {department}")
        for idx, patient in enumerate(self.departments[department], start=1):
            print(f"{idx}. {patient.name} (Token {patient.token}) - {patient.status}")

    def search_patient(self, token):
        for dept in self.departments.values():
            for patient in dept:
                if patient.token == token:
                    print(f"\nPatient Found:\nName: {patient.name}\nAge: {patient.age}\n"
                          f"Department: {patient.department}\nStatus: {patient.status}")
                    return patient
        print("Patient not found.")
        return None

    def update_status(self, token, status="Consulted"):
        patient = self.search_patient(token)
        if patient:
            patient.status = status
            print(f"Patient Status Updated Successfully\n{patient.name} (Token {patient.token}) marked as {status}")

    def generate_daily_report(self):
        print("\nDaily OPD Summary Report")
        total = sum(len(dept) for dept in self.departments.values())
        consulted = sum(1 for dept in self.departments.values() for p in dept if p.status == "Consulted")
        pending = total - consulted
        print(f"Total Patients: {total}\nConsulted: {consulted}\nPending: {pending}")
        print("Department-wise Workload:")
        for dept, patients in self.departments.items():
            print(f"- {dept}: {len(patients)}")

# ------------------ DEMO RUN ------------------
if __name__ == "__main__":
    hs = HospitalSystem()

    # Register patients
    hs.register_patient("Rahul Sharma", 32, "Cardiology")
    hs.register_patient("Anita Verma", 45, "Orthopedics")
    hs.register_patient("Priya Singh", 29, "Cardiology", emergency=True)

    # Show queues
    hs.show_queue("Cardiology")

    # Search patient
    hs.search_patient("C101")  # Example token

    # Update status
    hs.update_status("C101")

    # Generate report
    hs.generate_daily_report()