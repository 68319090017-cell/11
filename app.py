import streamlit as st

# -----------------------------
# Initial Data
# -----------------------------
menu = {
    "Americano": {"price": 50, "coffee": 10, "milk": 0},
    "Latte": {"price": 60, "coffee": 10, "milk": 20},
    "Cappuccino": {"price": 65, "coffee": 10, "milk": 15}
}

# Initialize session state
if "stock" not in st.session_state:
    st.session_state.stock = {"coffee": 1000, "milk": 2000}

if "orders" not in st.session_state:
    st.session_state.orders = []

# -----------------------------
# UI
# -----------------------------
st.title("☕ ระบบ POS ร้านกาแฟ 'เมล็ดหอม'")

menu_tab, stock_tab, order_tab = st.tabs(["รับออเดอร์", "สต็อกวัตถุดิบ", "รายการออเดอร์"])

# -----------------------------
# Order Tab
# -----------------------------
with menu_tab:
    st.header("📋 รับออเดอร์")
    customer_type = st.radio("ประเภทออเดอร์", ["หน้าร้าน", "Pre-order"])
    drink = st.selectbox("เลือกเมนู", list(menu.keys()))
    quantity = st.number_input("จำนวนแก้ว", min_value=1, step=1)

    if st.button("ยืนยันออเดอร์"):
        required_coffee = menu[drink]["coffee"] * quantity
        required_milk = menu[drink]["milk"] * quantity

        if (st.session_state.stock["coffee"] >= required_coffee and
            st.session_state.stock["milk"] >= required_milk):

            # Cut stock
            st.session_state.stock["coffee"] -= required_coffee
            st.session_state.stock["milk"] -= required_milk

            total_price = menu[drink]["price"] * quantity

            st.session_state.orders.append({
                "type": customer_type,
                "menu": drink,
                "qty": quantity,
                "price": total_price,
                "payment": "E-Payment"
            })

            st.success(f"รับออเดอร์สำเร็จ 💳 ยอดชำระ {total_price} บาท")
        else:
            st.error("❌ วัตถุดิบไม่เพียงพอ")

# -----------------------------
# Stock Tab
# -----------------------------
with stock_tab:
    st.header("📦 สต็อกวัตถุดิบ")
    st.write(f"☕ เมล็ดกาแฟคงเหลือ: {st.session_state.stock['coffee']} กรัม")
    st.write(f"🥛 นมคงเหลือ: {st.session_state.stock['milk']} มล.")

# -----------------------------
# Order List Tab
# -----------------------------
with order_tab:
    st.header("📊 รายการออเดอร์")
    if st.session_state.orders:
        st.table(st.session_state.orders)
    else:
        st.info("ยังไม่มีออเดอร์")
