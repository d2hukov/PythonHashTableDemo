def hash_function(key, table_size):
    return hash(key) % table_size

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]  # list of lists (chaining method)

    def insert(self, key, value):
        index = hash_function(key, self.size)
        # check if the key already exists in the table
        for pair in self.table[index]:
            if pair[0] == key:
                pair = (key, value)
                print(f"Updated record for key '{key}'.")
                return
        # if the key is new — add it
        self.table[index].append((key, value))
        print(f"Added: {key} → {value}")

    def search(self, key):
        index = hash_function(key, self.size)
        for pair in self.table[index]:
            if pair[0] == key:
                print(f"Found: {pair[0]} → {pair[1]}")
                return
        print(f"Key '{key}' not found.")

    def delete(self, key):
        index = hash_function(key, self.size)
        for i, pair in enumerate(self.table[index]):
            if pair[0] == key:
                del self.table[index][i]
                print(f"Key '{key}' deleted.")
                return
        print(f"Key '{key}' not found for deletion.")

    def display(self):
        print("\n--- Hash Table Content ---")
        for i, bucket in enumerate(self.table):
            print(f"[{i}]: {bucket}")

# Menu
def main():
    # create a table
    size = 10
    hash_table = HashTable(size)

    while True:
        print("Menu")
        print("1. Add employee")
        print("2. Find employee")
        print("3. Delete employee")
        print("4. Show table")
        print("5. Exit")
        choice = input("Choose an action (1–5): ")

        if choice == "1":
            key = input("Enter employee ID or name: ")
            value = input("Enter info (position, salary): ")
            hash_table.insert(key, value)

        elif choice == "2":
            key = input("Enter key to search: ")
            hash_table.search(key)

        elif choice == "3":
            key = input("Enter key to delete: ")
            hash_table.delete(key)

        elif choice == "4":
            hash_table.display()

        elif choice == "5":
            print("Program finished.")
            break

        else:
            print("Error: invalid choice. Try again.")

if __name__ == "__main__":
    main()
