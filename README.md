### Movie Ticket Booking System

A lightweight, interactive command-line interface (CLI) application built with Python. This project simulates a real-world cinema ticketing system, allowing users to browse movies, choose showtimes, visually select seats, and generate a final booking receipt.

### 🚀 Features

*   **Interactive Menu**: User-friendly console navigation for customer or admin paths.
*   **Movie & Showtime Selection**: Dynamically displays current movies and operational time slots.
*   **Visual Seat Mapping**: Displays a grid showing open seats (`[ ]`) and occupied seats (`[X]`).
*   **Price Calculation**: Computes totals instantly based on ticket quantity and mock service fees.
*   **Persistent Storage**: Uses a local JSON file as a lightweight database to save booking history and seat status.

### 🛠️ Tech Stack

*   **Language**: Python 3.8+
*   **Data Storage**: JSON (Python standard `json` module)

### 📦 Installation & Setup

1.  **Clone the repository:**
    
    bash
    
        git clone https://github.com
        cd movie-ticket-booking
        
    
    Use code with caution.
    
2.  **Run the application:**
    
    bash
    
        python main.py
        
    
    Use code with caution.
    
    *(No external dependencies or pip installations required!)*

### 🖥️ Usage Demo

text

    --- Welcome to Cinema Ticketing ---
    1. View Movies & Book Tickets
    2. Exit
    
    Select option: 1
    
    Available Movies:
    1. Inception (14:00, 18:00)
    2. Interstellar (15:30, 21:00)
    
    Select movie number: 1
    Select showtime: 14:00
    
    Screen This Way
    [A1] [A2] [X ] [A4]
    [B1] [B2] [B3] [B4]
    
    Enter seat to book (e.g., A1): A1
    Booking Confirmed! Total: $12.00. Reference ID: #TXT9482
    

Use code with caution.

### 📂 Project Structure

text

    movie-ticket-booking/
    │
    ├── main.py          # Main application loop and entry point
    ├── database.json    # Local storage for bookings and seat layouts (auto-generated)
    └── README.md        # Project documentation
    

Use code with caution.

### 📝 License

Distributed under the MIT License. See `LICENSE` for more information.
