## 📄 CONTRACT: 99ACRES DATA PIPELINE

**Client:** "Kolkata Realty Solutions"
**Rate:** Fixed Bid
**Deadline:** ASAP

### **THE OBJECTIVE**

We need a robust data extraction tool for **99acres.com**. Our agents need a daily feed of **2 BHK apartments for rent/sale in Kolkata** to call owners before our competitors do.

### **TECHNICAL REQUIREMENTS**

1. **Source:** `https://www.99acres.com`
2. **Tech Stack:** Python + Playwright.
3. **Methodology:** **Strictly API Interception.**
* *Constraint:* You are **FORBIDDEN** from parsing HTML (`div`, `span`, `class`). You must intercept the raw JSON response flowing between the backend and the frontend.


4. **Anti-Bot Compliance:** The script must use realistic User-Agents and handle standard site loading without getting blocked immediately.

### **DELIVERABLES**

A Python script (`estate_bot.py`) that generates a file named `leads.csv` with the following headers:

* `Property_ID`
* `Title` (e.g., "2 BHK Apartment in Salt Lake")
* `Price` (Raw number or formatted string)
* `Area_SqFt`
* **`Dealer_vs_Owner`** (Crucial: Must identify who posted it)
* `Listing_URL`

### **HINTS (INTERNAL DEV NOTES)**

* Don't look for GET requests. 99acres search is likely a **POST** request.
* The API endpoint usually contains the string `search` or `srp`.
* The response JSON is deeply nested; you will need to hunt for a key called `properties` or `srpTuple`.

**Status:** `ASSIGNED` to @Gurnoor.
**Action:** Submit the code when the CSV generates successfully.