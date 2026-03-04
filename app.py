import streamlit as st
import pandas as pd

# PAGE CONFIG
st.set_page_config(
    page_title="ActivityHub Admin Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
    <style>
        body { font-family: 'DM Sans', sans-serif; }
        .admin-header {
            background: linear-gradient(135deg, #0d1b2a, #1b2e45);
            padding: 20px 30px;
            border-radius: 12px;
            border-left: 5px solid #c9a84c;
            margin-bottom: 25px;
        }
        .admin-header h1 {
            color: #c9a84c;
            font-size: 28px;
            margin: 0;
        }
        .admin-header p {
            color: rgba(255,255,255,0.6);
            font-size: 13px;
            margin: 4px 0 0 0;
        }
        .admin-badge {
            background: #c9a84c;
            color: #0d1b2a;
            padding: 3px 10px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 1px;
        }
        .metric-card {
            background: #0d1b2a;
            border-radius: 12px;
            padding: 18px;
            text-align: center;
            border-bottom: 3px solid #c9a84c;
        }
        .metric-value {
            font-size: 36px;
            font-weight: 800;
            color: #c9a84c;
        }
        .metric-label {
            font-size: 12px;
            color: rgba(255,255,255,0.6);
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        .section-title {
            font-size: 16px;
            font-weight: 700;
            color: #0d1b2a;
            border-left: 4px solid #c9a84c;
            padding-left: 10px;
            margin-bottom: 15px;
        }
    </style>
""", unsafe_allow_html=True)

# HARDCODED REGISTRATION DATA (matches ActivityHub form fields exactly)
data = {
    "Reg ID": [
        "REG-100123", "REG-100456", "REG-100789", "REG-101012",
        "REG-101345", "REG-101678", "REG-101901", "REG-102234",
        "REG-102567", "REG-102890", "REG-103123", "REG-103456",
        "REG-103789", "REG-104012", "REG-104345"
    ],
    "Full Name": [
        "Arjun Sharma", "Priya Singh", "Rahul Verma", "Ananya Reddy",
        "Karthik Nair", "Sneha Patel", "Vikram Rao", "Divya Menon",
        "Aakash Gupta", "Pooja Iyer", "Rohit Kumar", "Meera Joshi",
        "Suresh Babu", "Lakshmi Prasad", "Nikhil Tiwari"
    ],
    "Student ID": [
        "2023CS045", "2022IT032", "2023EC078", "2022CS019",
        "2023ME054", "2022IT067", "2023CS088", "2022EC041",
        "2023IT023", "2022CS056", "2023ME039", "2022IT015",
        "2023CS072", "2022EC093", "2023IT047"
    ],
    "Email": [
        "arjun@college.edu", "priya@college.edu", "rahul@college.edu",
        "ananya@college.edu", "karthik@college.edu", "sneha@college.edu",
        "vikram@college.edu", "divya@college.edu", "aakash@college.edu",
        "pooja@college.edu", "rohit@college.edu", "meera@college.edu",
        "suresh@college.edu", "lakshmi@college.edu", "nikhil@college.edu"
    ],
    "Phone": [
        "9876543210", "8765432109", "7654321098", "9765432108",
        "8654321097", "7543210986", "9543210875", "8432109764",
        "7321098653", "9210987542", "8109876431", "7098765320",
        "9987654219", "8876543108", "7765431097"
    ],
    "Department": [
        "Computer Science & Engineering", "Information Technology",
        "Electronics & Communication", "Computer Science & Engineering",
        "Mechanical Engineering", "Information Technology",
        "Computer Science & Engineering", "Electronics & Communication",
        "Information Technology", "Computer Science & Engineering",
        "Mechanical Engineering", "Information Technology",
        "Computer Science & Engineering", "Electronics & Communication",
        "Information Technology"
    ],
    "Year": [
        "2nd Year", "3rd Year", "2nd Year", "3rd Year",
        "2nd Year", "4th Year", "2nd Year", "3rd Year",
        "2nd Year", "3rd Year", "2nd Year", "4th Year",
        "2nd Year", "3rd Year", "2nd Year"
    ],
    "Event": [
        "National Hackathon 2025", "Annual Cultural Fest",
        "Inter-College Cricket", "AI & ML Workshop",
        "National Hackathon 2025", "Fine Arts Exhibition",
        "AI & ML Workshop", "Annual Cultural Fest",
        "National Hackathon 2025", "Inter-College Cricket",
        "AI & ML Workshop", "Annual Cultural Fest",
        "National Hackathon 2025", "Fine Arts Exhibition",
        "Inter-College Cricket"
    ],
    "T-Shirt Size": [
        "L", "M", "XL", "S", "XL", "M",
        "L", "S", "XL", "M", "L", "S",
        "XL", "M", "L"
    ],
    "Status": [
        "Confirmed", "Confirmed", "Pending", "Confirmed",
        "Confirmed", "Pending", "Confirmed", "Confirmed",
        "Pending", "Confirmed", "Confirmed", "Pending",
        "Confirmed", "Confirmed", "Pending"
    ]
}

df = pd.DataFrame(data)

# EVENT CAPACITY DATA
event_capacity = {
    "National Hackathon 2025": 20,
    "Annual Cultural Fest":    30,
    "Inter-College Cricket":   35,
    "AI & ML Workshop":        28,
    "Fine Arts Exhibition":    42
}

# ─── HEADER ───────────────────────────────────────────────────────────────────
st.markdown("""
    <div class="admin-header">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <h1>🛡️ ActivityHub — Admin Dashboard</h1>
                <p>Student Activity Registration System &nbsp;|&nbsp; Admin Panel &nbsp;|&nbsp; Academic Year 2024–25</p>
            </div>
            <span class="admin-badge">ADMIN ACCESS</span>
        </div>
    </div>
""", unsafe_allow_html=True)

# ─── METRICS ROW ──────────────────────────────────────────────────────────────
confirmed = len(df[df["Status"] == "Confirmed"])
pending   = len(df[df["Status"] == "Pending"])
events    = df["Event"].nunique()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{len(df)}</div>
            <div class="metric-label">Total Registrations</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{confirmed}</div>
            <div class="metric-label">Confirmed</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{pending}</div>
            <div class="metric-label">Pending</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{events}</div>
            <div class="metric-label">Active Events</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─── SIDEBAR FILTERS ──────────────────────────────────────────────────────────
st.sidebar.markdown("## 🔧 Admin Filters")
st.sidebar.markdown("---")

event_filter = st.sidebar.selectbox(
    "Filter by Event",
    ["All Events"] + sorted(df["Event"].unique().tolist())
)

dept_filter = st.sidebar.selectbox(
    "Filter by Department",
    ["All Departments"] + sorted(df["Department"].unique().tolist())
)

year_filter = st.sidebar.selectbox(
    "Filter by Year",
    ["All Years"] + sorted(df["Year"].unique().tolist())
)

status_filter = st.sidebar.selectbox(
    "Filter by Status",
    ["All", "Confirmed", "Pending"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📋 Event Capacity")

# Show capacity per event in sidebar
event_counts = df["Event"].value_counts()
for event, capacity in event_capacity.items():
    registered = event_counts.get(event, 0)
    remaining  = capacity - registered
    st.sidebar.markdown(f"**{event}**")
    st.sidebar.progress(registered / capacity)
    st.sidebar.caption(f"{registered} registered | {remaining} seats left")

# ─── APPLY FILTERS ────────────────────────────────────────────────────────────
filtered_df = df.copy()

if event_filter  != "All Events":
    filtered_df = filtered_df[filtered_df["Event"] == event_filter]
if dept_filter   != "All Departments":
    filtered_df = filtered_df[filtered_df["Department"] == dept_filter]
if year_filter   != "All Years":
    filtered_df = filtered_df[filtered_df["Year"] == year_filter]
if status_filter != "All":
    filtered_df = filtered_df[filtered_df["Status"] == status_filter]

# ─── REGISTRATIONS TABLE ──────────────────────────────────────────────────────
st.markdown(f'<div class="section-title">📋 Registered Participants ({len(filtered_df)} records)</div>', unsafe_allow_html=True)
st.dataframe(filtered_df, use_container_width=True, hide_index=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─── CHARTS ROW ───────────────────────────────────────────────────────────────
col_a, col_b = st.columns(2)

with col_a:
    st.markdown('<div class="section-title">📊 Registrations per Event</div>', unsafe_allow_html=True)
    event_chart = df["Event"].value_counts().reset_index()
    event_chart.columns = ["Event", "Registrations"]
    st.bar_chart(event_chart.set_index("Event"))

with col_b:
    st.markdown('<div class="section-title">🎓 Registrations per Department</div>', unsafe_allow_html=True)
    dept_chart = df["Department"].value_counts().reset_index()
    dept_chart.columns = ["Department", "Count"]
    st.bar_chart(dept_chart.set_index("Department"))

st.markdown("<br>", unsafe_allow_html=True)

# ─── FOOTER ───────────────────────────────────────────────────────────────────
st.markdown("""
    <hr>
    <div style="text-align:center; color:#888; font-size:12px; padding:10px 0;">
        🛡️ <strong>ActivityHub Admin Panel</strong> &nbsp;|&nbsp;
        Student Activity Registration System &nbsp;|&nbsp;
        Academic Project © 2025 &nbsp;|&nbsp;
        <span style="color:#c9a84c;">Restricted Access — Admins Only</span>
    </div>
""", unsafe_allow_html=True)
