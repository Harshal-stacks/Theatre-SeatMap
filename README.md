# 🎬 Theatre SeatMap

A simple theatre seating chart application built using Python and Streamlit. It displays 80 seats arranged in 8 rows (A–H), with 10 seats in each row.

## Features

- Displays 8 rows and 10 seats per row.
- Shows available and blocked seats.
- Allows users to reverse the row display order (A–H or H–A).
- Displays total, available, and blocked seat counts.
- Uses colour indicators to distinguish seat availability.

## Seat Blocking Rules

The following seats are blocked:

- C5
- D5
- E5
- F5
- H1
- H10

**Seat Summary:**
- Total Seats: 80
- Available Seats: 74
- Blocked Seats: 6

## Technologies Used

- Python
- Streamlit
- HTML/CSS (for styling)

## Library Requirements

The project requires the following Python library:

- Streamlit >= 1.36.0

## Installation and Execution

### Step 1: Open the project folder in Terminal

```bash
cd path/to/project
```

### Step 2: Install the required library

```bash
python -m pip install "streamlit>=1.36.0"
```

### Step 3: Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## Run Unit Tests

To execute the unit tests, run:

```bash
python -m unittest test_seatmap.py
```

## Project Files

- `app.py` – Main Streamlit application and user interface.
- `seatmap_logic.py` – Contains the seat allocation and blocking logic.
- `test_seatmap.py` – Contains unit tests for the seat map functionality.
- `README.md` – Project documentation and installation instructions.

## How It Works

The application uses nested for loops to generate the seating arrangement.

1. The outer loop generates rows A to H.
2. The inner loop generates seats 1 to 10.
3. An if-condition checks whether a seat follows the blocking rules.
4. Available and blocked seats are counted separately.
5. The Streamlit interface displays the completed seating chart.

The row reversal option changes only the display order, not the seat allocation rules.
