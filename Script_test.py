import requests

BASE_URL = "http://127.0.0.1:8000"

def test_users():
    print("=== Testing Users ===")
    
    # Create user
    user_data = {"name": "Alice", "age": 25}
    resp = requests.post(f"{BASE_URL}/users/", json=user_data)
    user = resp.json()
    print("Created user:", user)
    user_id = user["user_id"]

    # Read all users
    resp = requests.get(f"{BASE_URL}/users/")
    print("All users:", resp.json())

    # Read single user
    resp = requests.get(f"{BASE_URL}/users/{user_id}")
    print("Single user:", resp.json())

    # Update user
    updated_data = {"name": "Alice Updated", "age": 26}
    resp = requests.put(f"{BASE_URL}/users/{user_id}", json=updated_data)
    print("Updated user:", resp.json())

    # Delete user
    resp = requests.delete(f"{BASE_URL}/users/{user_id}")
    print("Delete user response:", resp.json())

def test_books():
    print("\n=== Testing Books ===")
    
    # First, create a user to own the book
    user_data = {"name": "Bob", "age": 30}
    resp = requests.post(f"{BASE_URL}/users/", json=user_data)
    user = resp.json()
    owner_id = user["user_id"]

    # Create book
    book_data = {"title": "My First Book", "price": 500}
    resp = requests.post(f"{BASE_URL}/books/?owner_id={owner_id}", json=book_data)
    book = resp.json()
    print("Created book:", book)
    book_id = book["book_id"]

    # Read all books
    resp = requests.get(f"{BASE_URL}/books/")
    print("All books:", resp.json())

    # Read single book
    resp = requests.get(f"{BASE_URL}/books/{book_id}")
    print("Single book:", resp.json())

    # Update book
    updated_book = {"title": "My Updated Book", "price": 600}
    resp = requests.put(f"{BASE_URL}/books/{book_id}", json=updated_book)
    print("Updated book:", resp.json())

    # Delete book
    resp = requests.delete(f"{BASE_URL}/books/{book_id}")
    print("Delete book response:", resp.json())

    # Clean up user
    requests.delete(f"{BASE_URL}/users/{owner_id}")

if __name__ == "__main__":
    test_users()
    test_books()
