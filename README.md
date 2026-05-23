# GovTender Priority System - Web Dashboard

A premium, interactive web interface for the Government Tender Prioritization System. This dashboard connects to your custom Python Data Structures (Max-Heap and Doubly Linked List) completely in real-time.

---

## 🚀 How to Run the App (One-Click)

1. Double-click the **`start.bat`** file in this directory.
2. The script will automatically install Flask (if needed), start the server, and open your web browser to `http://127.0.0.1:5000`.

---

## 📂 Project Structure (Where is What)

```
DSA Project G4/
│
├── start.bat                 <-- ⚡ One-click shortcut to launch the app
├── app.py                    <-- 🌐 The Flask web server connecting the UI to Python logic
│
├── templates/
│   └── index.html            <-- 🎨 Dashboard structures, panels, and tabs
│
├── static/
│   ├── style.css             <-- 💎 Beautiful "glassmorphism" dark-first styles & animations
│   └── script.js             <-- 🧠 Handles live-updating lists, edits, and server requests
│
└── [Existing Core Logic] (Unmodified)
    ├── tender_system.py      <-- Core prioritization CLI logic
    ├── max_heap.py           <-- Max-Heap structure for Urgency Queue
    ├── doubly_linked_list.py <-- Doubly Linked List for chronological Audit Log
    └── tenders.csv           <-- Sample data source
```

---

## 💡 Key Features & How to Use Them

- **Load Tenders:** Click the **"Load Tenders"** button on the bottom left of the sidebar to import initial data from `tenders.csv`.
- **Live Urgency Re-sorting:** Under the **Priority Queue** tab, edit any urgency value directly in the input field and click the green checkmark (or press **Enter**). The list will immediately re-sort in real time.
- **Process Tenders:** On the main dashboard, press **Approve** or **Reject** on the next highest priority tender to move it into the audit logs.
- **Audit Logs:** Under the **Audit Log** tab, toggle chronological or reverse-chronological order instantly.
- **Search & Update:** Under the **Search & Update** tab, look up approved tenders by sector/budget or update urgency scores manually by ID.
