# 🛡️ ThreatScope Lite — Network Threat Visibility Dashboard

ThreatScope Lite is a **Python-based cybersecurity visibility dashboard** built as a beginner-friendly blue team project.

The project uses **Wireshark packet captures**, exported CSV traffic logs, and Python analysis to identify repeated high-volume destinations, summarize packet activity, and visualize suspicious network behavior in a clean Streamlit dashboard.

---

## 🚀 Features
- 🌐 Wireshark packet capture analysis
- 📦 top destination IP visibility
- 🚨 repeated high-risk destination detection
- 🗃️ SQLite traffic storage
- 📝 markdown analyst report generation
- 📈 Streamlit packet volume dashboard
- 📸 screenshot-ready visualization
- 🧠 basic threat baselining workflow

---

## 🛠️ Tech Stack
- Python
- Streamlit
- SQLite
- Wireshark
- Pandas
- VS Code

---

## 📂 Project Structure
```text
WEEK1/
├── pcaps/
├── sample_logs/
├── database/
├── reports/
├── screenshots/
├── threatscope_lite.py
└── README.md
```

---

## 🏗️ Architecture Flow
Wireshark Capture → CSV Export → Python Parser → SQLite → Markdown Report → Streamlit Dashboard

---

## 📸 Dashboard Preview
Add your final Streamlit screenshot inside:

screenshots/dashboard.png

Then use:

```markdown
![ThreatScope Lite Dashboard](screenshots/dashboard.png)
```

---

## 🧠 Learning Outcomes
This project demonstrates:
- packet flow visibility
- top destination baselining
- repeated communication detection
- Python data visualization
- analyst reporting workflow
- beginner SOC dashboarding