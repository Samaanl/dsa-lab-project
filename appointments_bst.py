class BSTNode:
    def __init__(self, time_slot, patient_name):
        self.time_slot = time_slot  # e.g., 900 for 9:00 AM, 1430 for 2:30 PM
        self.patient_name = patient_name
        self.left = None
        self.right = None

class AppointmentBST:
    """
    Binary Search Tree (BST) for keeping Doctor Appointments sorted chronologically.
    Why BST? Allows fast insertions and searches of time slots in O(log N) time,
    while keeping the entire daily schedule implicitly sorted!
    Time Complexity:
    - Insert: O(log N) average
    - Search: O(log N) average
    - In-order Traversal: O(N) -> Perfectly sorted schedule!
    """
    def __init__(self):
        self.root = None

    def insert(self, time_slot, patient_name):
        if self.root is None:
            self.root = BSTNode(time_slot, patient_name)
            print(f"[BST] Appt booked for {patient_name} at {time_slot}")
        else:
            self._insert_recursive(self.root, time_slot, patient_name)

    def _insert_recursive(self, node, time_slot, patient_name):
        if time_slot < node.time_slot:
            if node.left is None:
                node.left = BSTNode(time_slot, patient_name)
                print(f"[BST] Appt booked for {patient_name} at {time_slot}")
            else:
                self._insert_recursive(node.left, time_slot, patient_name)
        elif time_slot > node.time_slot:
            if node.right is None:
                node.right = BSTNode(time_slot, patient_name)
                print(f"[BST] Appt booked for {patient_name} at {time_slot}")
            else:
                self._insert_recursive(node.right, time_slot, patient_name)
        else:
            print(f"[Error] Timeslot {time_slot} is double-booked. Pick another time!")

    def search(self, time_slot):
        # Find if a specific time is booked
        return self._search_recursive(self.root, time_slot)

    def _search_recursive(self, node, time_slot):
        if node is None:
            return None # Time slot is free
        if node.time_slot == time_slot:
            return node.patient_name
        
        if time_slot < node.time_slot:
            return self._search_recursive(node.left, time_slot)
        else:
            return self._search_recursive(node.right, time_slot)

    def print_schedule(self):
        print("\n--- Doctor's Schedule (Chronological Order) ---")
        if self.root is None:
            print("No appointments for today.")
        else:
            self._inorder(self.root)
        print("-----------------------------------------------")

    def _inorder(self, node):
        # Left -> Root -> Right (This guarantees ascending chronological order)
        if node is not None:
            self._inorder(node.left)
            # Formatting time (900 -> 09:00)
            formatted_time = f"{str(node.time_slot).zfill(4)[:2]}:{str(node.time_slot).zfill(4)[2:]}"
            print(f"Time: {formatted_time} | Patient: {node.patient_name}")
            self._inorder(node.right)
