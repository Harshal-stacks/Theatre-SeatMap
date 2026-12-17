import streamlit as st

from seatmap_logic import SEATS_PER_ROW, create_seat_map


# ------------------------- Streamlit interface -------------------------
st.set_page_config(page_title="Theatre SeatMap", page_icon="🎬", layout="wide")

st.markdown(
    """
    <style>
    .main-title {font-size: 2rem; font-weight: 750; margin-bottom: 0.1rem;}
    .sub-title {color: #9CA3AF; margin-bottom: 1.4rem;}
    .screen {
        background: linear-gradient(90deg, #374151, #6B7280, #374151);
        color: white; text-align: center; padding: 0.55rem;
        border-radius: 10px; letter-spacing: 0.18rem;
        font-size: 0.82rem; font-weight: 700; margin: 0.4rem 5% 1.3rem;
    }
    .row-label {font-weight: 700; text-align: center; padding-top: 0.45rem;}
    .seat {
        border-radius: 7px; text-align: center; padding: 0.42rem 0.05rem;
        font-size: 0.72rem; font-weight: 650; min-width: 0;
        border: 1px solid transparent;
    }
    .available {background: #DCFCE7; color: #166534; border-color: #86EFAC;}
    .blocked {background: #E5E7EB; color: #4B5563; border-color: #9CA3AF;}
    .legend {font-size: 0.85rem; color: #9CA3AF;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="main-title">🎬 Theatre SeatMap</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">A simple seating chart for box-office staff</div>',
    unsafe_allow_html=True,
)

col1, col2 = st.columns([2, 1])
with col1:
    row_order = st.radio(
        "Row order",
        ["A to H", "H to A"],
        horizontal=True,
        help="Change the display order without changing the seat rules.",
    )
with col2:
    st.caption("8 rows · 10 seats per row")

reverse_rows = row_order == "H to A"
seat_map, available_count, blocked_count = create_seat_map(reverse_rows)
total_count = available_count + blocked_count

metric1, metric2, metric3 = st.columns(3)
metric1.metric("Total seats", total_count)
metric2.metric("Available", available_count)
metric3.metric("Blocked", blocked_count)

st.markdown('<div class="screen">SCREEN</div>', unsafe_allow_html=True)

# Print the seating chart. Each row contains one row label and ten seats.
for row, seats in seat_map:
    columns = st.columns([0.45] + [1] * SEATS_PER_ROW, gap="small")
    with columns[0]:
        st.markdown(f'<div class="row-label">{row}</div>', unsafe_allow_html=True)

    for index, seat in enumerate(seats, start=1):
        seat_class = "blocked" if seat["blocked"] else "available"
        with columns[index]:
            st.markdown(
                f'<div class="seat {seat_class}">{seat["label"]}</div>',
                unsafe_allow_html=True,
            )

st.markdown("---")
legend1, legend2 = st.columns(2)
with legend1:
    st.markdown('<div class="legend">🟩 Available seat</div>', unsafe_allow_html=True)
with legend2:
    st.markdown('<div class="legend">⬜ Blocked seat ([XX])</div>', unsafe_allow_html=True)

with st.expander("How the program works"):
    st.write(
        "The outer for loop creates rows A to H using chr(65 + i). "
        "The inner for loop visits seats 1 to 10. An if-condition checks "
        "the blocked-seat rules. The program counts blocked and available "
        "seats while building the map."
    )
    st.code(
        'for i in range(8):\n'
        '    row = chr(65 + i)\n'
        '    for seat_number in range(1, 11):\n'
        '        if is_blocked(row, seat_number):\n'
        '            blocked += 1\n'
        '        else:\n'
        '            available += 1',
        language="python",
    )

st.caption("Seat rules: C5, D5, E5, F5, H1 and H10 are blocked.")