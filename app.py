import streamlit as st
import pandas as pd
import random
import numpy as np

st.title("⚡ Ultra-Fast Finder — 10 Unique EXACTLY-ONE 5-Match Results (7-Number Lottery)")

st.write("""
Upload an Excel file where Column A contains tickets (7 numbers, comma-separated).

This optimized tool finds **10 unique 7-number combinations**, each satisfying:
- **Exactly ONE ticket matches exactly 5 numbers**
- **No ticket matches 6 or 7 numbers**
- **All other tickets have 0–4 matches only**
- Fast randomized & vectorized searching (much faster!)
""")

# -----------------------------
# File Upload
# -----------------------------
file = st.file_uploader("Upload Excel file", type=["xlsx"])

if file:
    df = pd.read_excel(file)
    tickets = [list(map(int, str(x).split(','))) for x in df.iloc[:, 0]]

    # Convert to numpy for vectorized speed
    tickets_np = np.array(tickets)

    st.success(f"Loaded {len(tickets)} tickets successfully.")

    # -----------------------------
    # Function: count matches (vectorized)
    # -----------------------------
    def count_matches_vectorized(combo):
        """
        Vectorized matching of combo against all tickets.
        Returns array of match counts.
        """
        combo_arr = np.array(combo)
        return np.sum(np.isin(tickets_np, combo_arr), axis=1)

    # -----------------------------
    # Start Search
    # -----------------------------
    if st.button("Start Fast Search"):
        st.write("⚡ Searching ultra-fast... please wait...")

        results = []
        seen = set()

        MAX_ITER = 300000   # random search cycles
        numbers = list(range(1, 38))

        for _ in range(MAX_ITER):
            # random 7-number combination
            combo = tuple(sorted(random.sample(numbers, 7)))

            if combo in seen:
                continue
            seen.add(combo)

            match_counts = count_matches_vectorized(combo)

            # exactly one 5-match?
            if np.sum(match_counts == 5) != 1:
                continue

            # no 6 or 7 matches?
            if np.any(match_counts >= 6):
                continue

            # valid result found
            results.append(combo)

            if len(results) >= 10:
                break

        # -----------------------------
        # Show Results
        # -----------------------------
        if results:
            st.success(f"🎉 Found {len(results)} valid combinations!")
            st.write("### 🔥 EXACTLY ONE 5-MATCH RESULTS:")

            for i, combo in enumerate(results, 1):
                st.code(f"{i}: " + ", ".join(map(str, combo)))

        else:
            st.error("No valid combinations found.")
            st.info("Try increasing MAX_ITER or rerun.")
