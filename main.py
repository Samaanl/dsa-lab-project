import sys
import time

# Importing all 5 custom DSA implementations
from triage_heap import PatientMaxHeap
from records_hash import HashTable
from appointments_bst import AppointmentBST
from navigation_graph import HospitalGraph
from pharmacy_queue import PharmacyQueue

def main():
    print("Initializing Medicare System...")
    # 1. Initialize Triage Heap
    triage = PatientMaxHeap()
    # 2. Initialize Hash Table (10 buckets)
    records = HashTable()
    # 3. Initialize BST 
    appointments = AppointmentBST()
    # 4. Initialize Shortest Path Graph
    hospital_nav = HospitalGraph()
    hospital_nav.setup_hospital_map()
    # 5. Initialize Pharmacy FIFO Queue
    pharmacy = PharmacyQueue()

    while True:
        print("\n" + "="*55)
        print("       MEDICARE - PATIENT LIFECYCLE TRACKER       ")
        print("="*55)
        
        print("--- PHASE 1: RECEPTION (Patient Arrival) ---")
        print("1. [Hash Table] Create / Update Patient Record")
        print("2. [Hash Table] Search Patient Record")
        print("3. [BST] Book a Future Doctor Appointment")
        print("4. [Heap] Walk-in: Admit to Emergency Triage")
        
        print("\n--- PHASE 2: MEDICAL WING (Doctor on Duty) ---")
        print("5. [BST] View Daily Schedule (Sorted in-order)")
        print("6. [Heap] Doctor calls NEXT Critical Patient")
        
        print("\n--- PHASE 3: POST-TREATMENT (Pharmacy & Exit) ---")
        print("7. [Graph] Patient Kiosk: Navigate to Pharmacy/Dept.")
        print("8. [Queue] Doctor sends Prescription to Pharmacy Line")
        print("9. [Queue] Pharmacy: Dispense Medicine & Checkout")
        
        print("\n0. Exit System")
        print("="*55)

        choice = input("Enter choice (0-9): ")

        if choice == '1':
            try:
                p_id = int(input("Enter Patient ID (Integer): "))
                name = input("Enter Patient Name: ")
                history = input("Enter Medical History Outline: ")
                records.insert(p_id, name, history)
            except ValueError:
                print("Patient ID must be an integer!")

        elif choice == '2':
            try:
                p_id = int(input("Enter Patient ID to Search: "))
                record = records.search(p_id)
                if record:
                    print(f"\nFOUND: ID: {record[0]} | Name: {record[1]} | History: {record[2]}")
                else:
                    print("\nRecord NOT FOUND. O(1) Search completed.")
            except ValueError:
                print("Patient ID must be an integer!")

        elif choice == '3':
            try:
                name = input("Enter Patient Name: ")
                time_slot = int(input("Enter Time Slot (e.g. 900, 1430, 1600): "))
                appointments.insert(time_slot, name)
            except ValueError:
                print("Time slot must be an integer!")

        elif choice == '4':
            name = input("Enter Patient Name: ")
            try:
                severity = int(input("Enter Severity (1-10, 10=Most Critical): "))
                triage.insert(severity, name)
            except ValueError:
                print("Severity must be an integer!")

        elif choice == '5':
            appointments.print_schedule()

        elif choice == '6':
            patient = triage.extract_max()
            if patient:
                print(f"\n[ALERT] Dr. STAT is Treating '{patient[1]}' (Severity: {patient[0]})")
            else:
                print("\nNo patients waiting in Triage.")

        elif choice == '7':
            print("\nAvailable Departments: Reception, Pharmacy, Waiting_Room, GP_Office, X-Ray, Emergency, Surgery, ICU")
            start = input("Patient is currently at: ")
            end = input("Patient wants to go to: ")
            print("\nCalculating shortest path dynamically using Dijkstra's Algorithm...")
            time.sleep(0.5)
            print(hospital_nav.get_shortest_path(start, end))

        elif choice == '8':
            name = input("Enter Patient Name who needs medication: ")
            pharmacy.enqueue(name)
            pharmacy.display()

        elif choice == '9':
            patient = pharmacy.dequeue()
            if patient == "Queue is already empty!":
                print(patient)
            else:
                print(f"[Queue] Served patient: {patient}. Handed over prescription. Checkout complete.")
                pharmacy.display()

        elif choice == '0':
            print("\nShutting down Medicare system. Goodbye!")
            sys.exit()
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
