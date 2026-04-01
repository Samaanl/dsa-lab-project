class HashTable:
    """
    Hash Table with Separate Chaining (Linked Lists style Arrays) for Collision Handling.
    Why Hash Table? To provide instant O(1) lookups for patient records based on a unique ID.
    Time Complexity:
    - Search: O(1) average, O(N) worst case (if all IDs hash to the same bucket).
    - Insert: O(1)
    """
    def __init__(self, size=10):
        self.size = size
        # Create 'size' empty lists (buckets) handles collisions via Separate Chaining
        self.table = [[] for _ in range(self.size)]

    def _hash_function(self, patient_id):
        # A simple modulo hash function to determine the bucket index.
        # It takes the integer ID and finds the remainder.
        return patient_id % self.size

    def insert(self, patient_id, name, medical_history):
        index = self._hash_function(patient_id)
        bucket = self.table[index]

        # Check if patient exists, if so update their record
        for i, (p_id, p_name, p_history) in enumerate(bucket):
            if p_id == patient_id:
                bucket[i] = (patient_id, name, medical_history)
                print(f"[Hash] Updated Record for ID {patient_id}")
                return
        
        # If not, append new record to the bucket list
        bucket.append((patient_id, name, medical_history))
        print(f"[Hash] Inserted Record for ID {patient_id}: {name}")

    def search(self, patient_id):
        index = self._hash_function(patient_id)
        bucket = self.table[index]

        # Scan the bucket for the matching ID
        for record in bucket:
            if record[0] == patient_id:
                return record # Returns (id, name, history)
        return None # Patient not found

    def display(self):
        print("\n--- Patient Database (Hash Table Structure) ---")
        for i, bucket in enumerate(self.table):
            print(f"Bucket [{i}]: {bucket}")
        print("-----------------------------------------------")
