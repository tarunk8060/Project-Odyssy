import sqlite3
class AdminPanel:
        def __init__(self):
            self.admins = {
                "Tarun": "tarun@80",
                "Vijay": "vijay$45",
                "Ravi": "ravi!988",
                "Karthik": "karthik^9876"
            }

        def login(self):
            username = input("Enter your username: ")
            password = input("Enter your password: ")

            if username in self.admins and self.admins[username] == password:
                print(" " * 30 + "Login successful")
                print(" " * 30 + "Welcome to Admin Panel")
                return True
            else:
                print("Invalid login")
                return False

        def add_movie(self):
            id = input("Enter movie ID: ")
            name = input("Enter movie name: ")
            language = input("Enter movie language: ")
            price = int(input("Enter ticket price: "))
            seats = int(input("Enter seats: "))
            screen = input("Enter screen number: ")

            conn = sqlite3.connect("movie.db")
            cursor = conn.cursor()

            cursor.execute("""
            INSERT INTO movies(id, name, language, price, seats_available, screen_no)
            VALUES (?, ?, ?, ?, ?, ?)
            """, (id, name, language, price, seats, screen))

            conn.commit()
            conn.close()

            print("Movie added successfully")

        def remove_movie(self):
            id = input("Enter movie ID to remove: ")

            conn = sqlite3.connect("movie.db")
            cursor = conn.cursor()

            cursor.execute("""
            DELETE FROM movies WHERE id=?
            """, (id,))

            conn.commit()
            conn.close()

            print("Movie removed successfully")

