import streamlit as st

# ---- محاسبات ----
def lots_from_risk(balance_usd, risk_pct, entry, stop, point_size, value_per_point_per_lot):
    stop_points = abs(entry - stop) / point_size
    risk_usd = balance_usd * risk_pct
    return risk_usd / (stop_points * value_per_point_per_lot)

def sl_tp_from_atr(entry, side, atr_value, k_atr=1.5, rr=2.0):
    if side == 'long':
        sl = entry - k_atr * atr_value
        tp = entry + rr * k_atr * atr_value
    else:
        sl = entry + k_atr * atr_value
        tp = entry - rr * k_atr * atr_value
    return sl, tp

# ---- رابط کاربری ----
st.title("📈 ماشین‌حساب مدیریت ریسک فارکس")

st.sidebar.header("تنظیمات معامله")

balance = st.sidebar.number_input("موجودی حساب (USD)", min_value=100.0, value=5000.0, step=100.0)
risk_pct = st.sidebar.number_input("ریسک (٪)", min_value=0.1, max_value=10.0, value=1.0, step=0.1) / 100
entry = st.sidebar.number_input("قیمت ورود", min_value=0.00001, value=1.1660, step=0.0001, format="%.5f")
side = st.sidebar.selectbox("جهت معامله", ["long", "short"])
atr_val = st.sidebar.number_input("ATR (مقدار نوسان)", min_value=0.00001, value=0.0015, step=0.0001, format="%.5f")

# نماد انتخابی (برای point size و value per point)
symbol = st.sidebar.selectbox("نماد", ["EURUSD", "XAUUSD (Gold)"])

# پارامتر قرارداد (بسته به سمبل)
if symbol == "EURUSD":
    point_size = 0.0001
    value_per_point_per_lot = 10
elif symbol == "XAUUSD (Gold)":
    point_size = 1.0     # طلا 1 دلار هر پوینت
    value_per_point_per_lot = 100   # بسته به بروکر ولی رایج همین است.

# اجرای محاسبه
if st.sidebar.button("محاسبه کن"):
    sl, tp = sl_tp_from_atr(entry, side, atr_val, k_atr=1.5, rr=2.0)
    lots = lots_from_risk(balance, risk_pct, entry, sl, point_size, value_per_point_per_lot)
    rr_ratio = abs((tp-entry)/(entry-sl))

    st.subheader("📊 پلن ترید")
    st.write(f"**جهت:** {side.upper()}")
    st.write(f"**Entry:** {entry:.5f}")
    st.write(f"**Stop Loss:** {sl:.5f}")
    st.write(f"**Take Profit:** {tp:.5f}")
    st.write(f"**Lots:** {lots:.2f}")
    st.write(f"**R:R:** {rr_ratio:.2f}")
    st.success("✅ محاسبه شد!")
