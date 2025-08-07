
import streamlit as st

# Mapping tables
code_letter_table = [
    (2, 8, 'A'), (9, 15, 'B'), (16, 25, 'C'), (26, 50, 'D'),
    (51, 90, 'E'), (91, 150, 'F'), (151, 280, 'G'), (281, 500, 'H'),
    (501, 1200, 'J'), (1201, 3200, 'K'), (3201, 10000, 'L'),
    (10001, 35000, 'M'), (35001, 150000, 'N'), (150001, 500000, 'P'),
    (500001, float('inf'), 'Q')
]

sample_size_table = {
    'A': 2, 'B': 3, 'C': 5, 'D': 8, 'E': 13, 'F': 20,
    'G': 32, 'H': 50, 'J': 80, 'K': 125, 'L': 200,
    'M': 315, 'N': 500, 'P': 800, 'Q': 1250
}

aql_5_accept_reject = {
    2: (0, 1), 3: (0, 1), 5: (0, 1), 8: (1, 2), 13: (1, 2),
    20: (2, 3), 32: (3, 4), 50: (5, 6), 80: (7, 8),
    125: (10, 11), 200: (14, 15), 315: (21, 22),
    500: (29, 30), 800: (42, 43), 1250: (56, 57)
}

# Function to calculate plan
def get_sample_plan(lot_size):
    for min_lot, max_lot, code in code_letter_table:
        if min_lot <= lot_size <= max_lot:
            sample_size = sample_size_table[code]
            accept, reject = aql_5_accept_reject[sample_size]
            return code, sample_size, accept, reject
    return None, None, None, None

# Streamlit UI
st.title("ANSI Z1.4 Sample Size Calculator (AQL 5%)")
lot_size = st.number_input("Enter Lot Size", min_value=2)

if lot_size:
    code, sample_size, accept, reject = get_sample_plan(lot_size)
    if code:
        st.success(f"""
        ✅ **Sample Plan for Lot Size {lot_size}**  
        - Code Letter: **{code}**  
        - Sample Size: **{sample_size}**  
        - Accept: **{accept}**  
        - Reject: **{reject}**  

        **Defaults**  
        - AQL: 5%  
        - Inspection Level: II  
        - Type: Normal  
        - Defect Class: Critical  
        """)
    else:
        st.error("Lot size out of supported range.")
