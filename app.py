import streamlit as st
import pandas as pd
import itertools

st.title("🎯 Exact ONE 5-Match Finder (7-number lottery)")

st.write("""
Upload an Excel file where Column A contains tickets,  
each ticket is 7 unique numbers between 1–37 (comma-separated).

This tool will find **one 7-number combination** that matches:
- **Exactly ONE ticket with EXACTLY 5 matching numbers**
- All other tickets must have **≤ 4 matches**
- No ticket is allowed to match 6 or 7 numbers
""")

# -----------------------------
# File Upload
# -----------------------------
file = st.file_uploader("Upload your Excel file", type=["xlsx"])

if file:
    df = pd.read_excel(file)
    tickets = [set(map(int, str(x).split(','))) for x in df.iloc[:, 0]]

    st.success(f"Loaded {len(tickets)} tickets.")

    # -----------------------------
    # Function to count matches
    # -----------------------------
    def count_matches(combo_set, ticket_set):
        return len(combo_set & ticket_set)

    # -----------------------------
    # Search Start Button
    # -----------------------------
    if st.button("Start Searching"):
        st.write("⏳ Searching... (may take 1–2 minutes)")

        numbers = list(range(1, 38))
        found_combo = None

        # We try all combinations of 7 from 1–37
        # 10 million total → too large
        # So we partial scan (adjustable)
        MAX_CHECK = 200000

        checked = 0

        for combo in itertools.combinations(numbers, 7):
            combo_set = set(combo)
            checked += 1

            five_match_count = 0
            invalid = False

            for t in tickets:
                m = count_matches(combo_set, t)

                if m == 5:
                    five_match_count += 1
                    if five_match_count > 1:
                        invalid = True
                        break
                elif m >= 6:
                    invalid = True
                    break

            if not invalid and five_match_count == 1:
                found_combo = combo
                break

            if checked >= MAX_CHECK:
                break

        # -----------------------------
        # RESULTS
        # -----------------------------
        if found_combo:
            st.success("🎉 Combination Found!")
            st.write("### 🔥 EXACTLY ONE 5-MATCH COMBINATION:")
            st.code(", ".join(map(str, found_combo)))
        else:
            st.error("No valid combination found in the scanned range.")
            st.write("Try increasing search depth or rerunning.")
