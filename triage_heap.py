class PatientMaxHeap:
    """
    Priority Queue using a Max-Heap.
    Why Max-Heap? Because the patient with the HIGHEST severity score (e.g., 10 over 1)
    needs to be treated first.
    Time Complexity:
    - Insert: O(log N)
    - Extract Max: O(log N)
    - Peek: O(1)
    """
    def __init__(self):
        # We store tuples: (severity_score, patient_name)
        self.heap = []

    def parent(self, i):
        return (i - 1) // 2

    def left_child(self, i):
        return 2 * i + 1

    def right_child(self, i):
        return 2 * i + 2

    def insert(self, severity, patient_name):
        # 1. Add new element to the bottom of the heap
        self.heap.append((severity, patient_name))
        # 2. Heapify UP to restore Max-Heap property
        self._heapify_up(len(self.heap) - 1)
        print(f"[Heap] Inserted Patient '{patient_name}' with Severity {severity}")

    def _heapify_up(self, index):
        # Swap with parent as long as the current node's severity > parent's severity
        while index > 0:
            parent_idx = self.parent(index)
            if self.heap[index][0] > self.heap[parent_idx][0]:
                self.heap[index], self.heap[parent_idx] = self.heap[parent_idx], self.heap[index]
                index = parent_idx
            else:
                break

    def extract_max(self):
        # Remove and return the patient with the highest priority (the root)
        if len(self.heap) == 0:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()

        # 1. Save root to return it
        max_patient = self.heap[0]
        # 2. Move the very last element to the root
        self.heap[0] = self.heap.pop()
        # 3. Heapify DOWN to restore Max-Heap property
        self._heapify_down(0)
        return max_patient

    def _heapify_down(self, index):
        max_idx = index
        left = self.left_child(index)
        right = self.right_child(index)
        n = len(self.heap)

        # Check if left child exists and is greater than current max
        if left < n and self.heap[left][0] > self.heap[max_idx][0]:
            max_idx = left

        # Check if right child exists and is greater than current max
        if right < n and self.heap[right][0] > self.heap[max_idx][0]:
            max_idx = right

        # If the largest is not the current node, swap and recursively heapify down
        if max_idx != index:
            self.heap[index], self.heap[max_idx] = self.heap[max_idx], self.heap[index]
            self._heapify_down(max_idx)

    def display(self):
        print("Triage Queue (Highest severity first):", self.heap)
