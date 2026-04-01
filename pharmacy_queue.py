class Node:
    def __init__(self, patient_name):
        self.patient_name = patient_name
        self.next = None

class PharmacyQueue:
    """
    Standard Queue (First-In-First-Out / FIFO) implemented using a Linked List.
    Why Linked List Queue? We need quick O(1) insertions at the tail (Enqueue) 
    and O(1) removals at the head (Dequeue). Arrays shift elements (O(N) time) when dequeuing, 
    but linked lists do not have to move memory around.
    """
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def enqueue(self, patient_name):
        # Add to the back of the line
        new_node = Node(patient_name)
        if self.rear is None: # Queue is currently empty
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        self.size += 1
        print(f"[Queue] {patient_name} added to pharmacy line.")

    def dequeue(self):
        # Remove from the front of the line
        if self.front is None:
            return "Queue is already empty!"
        
        patient = self.front.patient_name
        self.front = self.front.next
        
        # If the queue is now empty, reset rear
        if self.front is None:
            self.rear = None
            
        self.size -= 1
        return patient

    def display(self):
        if self.front is None:
            print("Pharmacy queue is empty.")
            return
            
        print("\n--- Current Pharmacy Queue (FIFO) ---")
        current = self.front
        position = 1
        while current is not None:
            print(f"{position}. {current.patient_name}")
            current = current.next
            position += 1
        print("-------------------------------------")
