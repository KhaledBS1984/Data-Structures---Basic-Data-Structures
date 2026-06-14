class ContactNode:
    """Represents a single contact node in a Doubly Linked List."""
    def __init__(self, name: str, phone: str):
        self.name = name
        self.phone = phone
        self.next = None  # Pointer to the next contact node
        self.prev = None  # Pointer to the previous contact node

    def __str__(self):
        return f"{self.name} - {self.phone}"


class ContactManagementSystem:
    def __init__(self):
        # Doubly Linked List structural anchors
        self.head = None
        self.tail = None
        
        # Hash Table for O(1) exact name lookups (Stores name -> node reference)
        self.hash_table = {}

    def add_contact(self, name: str, phone: str):
        """Adds a contact to both the Doubly Linked List and Hash Table."""
        # Clean inputs to maintain search uniformity
        name_clean = name.strip()
        phone_clean = phone.strip()

        if name_clean in self.hash_table:
            print("❌ Error: A contact with this exact name already exists.")
            return

        new_node = ContactNode(name_clean, phone_clean)

        # 1. Insert into Doubly Linked List (Appending to the end)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

        # 2. Store the exact same object reference in the Hash Table
        self.hash_table[name_clean] = new_node
        print(f"✅ Contact '{name_clean}' added successfully.")

    def naive_substring_match(self, text: str, pattern: str) -> bool:
        """Implements a basic Naive String Matching algorithm (case-insensitive)."""
        t_len = len(text)
        p_len = len(pattern)
        
        if p_len == 0:
            return True
        if p_len > t_len:
            return False

        # Convert to lowercase for user-friendly searching
        t_lower = text.lower()
        p_lower = pattern.lower()

        # Slide the pattern over the main text row by row
        for i in range(t_len - p_len + 1):
            match = True
            for j in range(p_len):
                if t_lower[i + j] != p_lower[j]:
                    match = False
                    break
            if match:
                return True
        return False

    def search_by_keyword(self, keyword: str):
        """Traverses the Doubly Linked List using substring matching to find contacts."""
        keyword_clean = keyword.strip()
        if not keyword_clean:
            print("⚠️ Please enter a valid keyword.")
            return

        print(f"\n🔍 Searching for contacts matching key: '{keyword_clean}'...")
        current = self.head
        found_any = False

        while current:
            if self.naive_substring_match(current.name, keyword_clean):
                print(f"👉 Match found: {current}")
                found_any = True
            current = current.next

        if not found_any:
            print("ℹ️ No matching contacts discovered.")

    def search_by_exact_name(self, name: str):
        """Uses the Hash Table dictionary for instant O(1) contact lookup."""
        name_clean = name.strip()
        print(f"\n🔍 Direct Lookup for name: '{name_clean}'...")
        
        # O(1) Check
        if name_clean in self.hash_table:
            contact_node = self.hash_table[name_clean]
            print(f"🎯 Match found: {contact_node}")
        else:
            print("ℹ️ Contact not found in index.")

    def display_all_forward(self):
        """Traverses from Head to Tail."""
        print("\n📋 Displaying All Contacts (Forward Order):")
        if not self.head:
            print("📭 The contact list is empty.")
            return

        current = self.head
        while current:
            print(f"🔹 {current}")
            current = current.next

    def display_all_backward(self):
        """Traverses backwards from Tail to Head."""
        print("\n📋 Displaying All Contacts (Backward Order):")
        if not self.tail:
            print("📭 The contact list is empty.")
            return

        current = self.tail
        while current:
            print(f"🔹 {current}")
            current = current.prev


# ---- Text-Based Application Interface Menu ----
def run_app():
    cms = ContactManagementSystem()
    
    # Pre-seeding a few elements for evaluation convenience
    cms.add_contact("Alice Smith", "1234567890")
    cms.add_contact("Bob Jones", "9876543210")
    cms.add_contact("Albert Camus", "5551234567")

    while True:
        print("\n==============================")
        print(" CONTACT MANAGEMENT INTERFACE ")
        print("==============================")
        print("1. Add Contact")
        print("2. Search by Keyword (Substring)")
        print("3. Search by Exact Name (Hash Lookup)")
        print("4. View All (Forward)")
        print("5. View All (Backward)")
        print("6. Exit")
        print("==============================")
        
        choice = input("Enter option (1-6): ").strip()
        
        if choice == '1':
            name = input("Name: ")
            phone = input("Phone: ")
            cms.add_contact(name, phone)
        elif choice == '2':
            keyword = input("Search keyword: ")
            cms.add_keyword(keyword) # Called internal route
            cms.search_by_keyword(keyword)
        elif choice == '3':
            name = input("Enter exact name: ")
            cms.search_by_exact_name(name)
        elif choice == '4':
            cms.display_all_forward()
        elif choice == '5':
            cms.display_all_backward()
        elif choice == '6':
            print("\n👋 System shutting down. Goodbye!")
            break
        else:
            print("⚠️ Invalid menu entry selected. Please enter a value between 1 and 6.")

if __name__ == "__main__":
    run_app()