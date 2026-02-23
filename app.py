# app.py
import streamlit as st
from page import book_page, member_page, borrow_page
from page import login_page
from page import admin_page
from page import report_page

# =========================
# Page config (ต้องอยู่บนสุด)
# =========================
st.set_page_config(
    page_title="ระบบยืม-คืนหนังสือ",
    page_icon="📚"
)

# =========================
# Session State
# =========================
if "is_logged_in" not in st.session_state:
    st.session_state["is_logged_in"] = False

if "user" not in st.session_state:
    st.session_state["user"] = None

if "page" not in st.session_state:
    st.session_state["page"] = "books"

# =========================
# Hide Streamlit multipage menu
# =========================
st.markdown(
    """
    <style>
    section[data-testid="stSidebarNav"] { display: none !important; }
    div[data-testid="stSidebarNav"] { display: none !important; }
    nav[data-testid="stSidebarNav"] { display: none !important; }
    </style>
    """,
    unsafe_allow_html=True
)

# =========================
# Login Gate
# =========================
if not st.session_state["is_logged_in"]:
    login_page.render_login()
    st.stop()

# =========================
# Header
# =========================
st.title("📚 ระบบยืม-คืนหนังสือ (Streamlit + SQLite)")
st.write("ตัวอย่าง Web App เชื่อมฐานข้อมูล (แนวคิด MVC)")

# =========================
# Sidebar: User info + Logout
# =========================
user = st.session_state.get("user") or {}
role = user.get("role", "")

st.sidebar.markdown(f"👤 ผู้ใช้: **{user.get('username', '-')}**")
st.sidebar.markdown(f"🧩 บทบาท: **{role or '-'}**")

if st.sidebar.button("🚪 Logout", use_container_width=True):
    st.session_state["is_logged_in"] = False
    st.session_state["user"] = None
    st.session_state["page"] = "books"
    st.rerun()

# =========================
# Sidebar Menu
# =========================
st.sidebar.markdown("## 📂 เมนู")

def nav_button(label, key, icon=""):
    if st.sidebar.button(f"{icon} {label}", use_container_width=True):
        st.session_state["page"] = key
        st.rerun()

nav_button("หนังสือ", "books", "📘")
nav_button("สมาชิก", "members", "👤")
nav_button("ยืม-คืน", "borrows", "🔁")


if role == "admin":
    nav_button("จัดการผู้ใช้", "admin", "🛠️")
    nav_button("รายงาน", "reports", "📊")

# ---------- Routing ----------
# ป้องกัน staff เข้าหน้า admin ด้วยการบังคับ routing
# เอาการบังคับ staff ไปหน้า borrows ออก (staff ทำได้ทุกอย่างแล้ว)

if st.session_state.page == "books":
    book_page.render_book()

elif st.session_state.page == "members":
    member_page.render_member()

elif st.session_state.page == "borrows":
    borrow_page.render_borrow()

elif st.session_state.page == "admin":
    # guard กัน staff เข้าหน้า admin แม้พยายามเปลี่ยน state เอง
    if role != "admin":
        st.warning("⚠ หน้านี้อนุญาตเฉพาะผู้ดูแลระบบ (admin) เท่านั้น")
    else:
        admin_page.render_admin()

elif st.session_state.page == "reports":
    if role != "admin":
        st.warning("⚠ หน้านี้อนุญาตเฉพาะผู้ดูแลระบบ (admin) เท่านั้น")
    else:
        report_page.render_report()

else:
    # fallback
    book_page.render_book()


