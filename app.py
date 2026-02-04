import streamlit as st
import pandas as pd

st.set_page_config(page_title="Yiki 7-Digit 9.9", page_icon="💹", layout="wide")

st.title("🎯 ยี่กี 1 นาที: ปักหน่วยล่าง 7 ตัว (อัตราจ่าย 9.9)")

# --- ส่วน Sidebar: รับข้อมูลและการเดินเงิน ---
with st.sidebar:
    st.header("⚙️ ตั้งค่าระบบ")
    raw_input = st.text_area("กรอกเลขล่างย้อนหลัง (เว้นวรรค)", "42 83 66 47 79 09 50", height=100)
    
    st.divider()
    st.header("💰 คำนวณการเดินเงิน (จ่าย 9.9)")
    base_bet = st.number_input("เงินเดิมพันเริ่มต้น (บาท/ตัว)", min_value=1.0, value=1.0, step=1.0)
    profit_rate = 9.9  # อัตราจ่ายตามที่คุณระบุ
    
    st.subheader("📊 แผนทบเงิน 5 รอบ")
    money_plan = []
    cumulative_loss = 0.0
    
    # สูตรทบสำหรับปัก 7 ตัว อัตราจ่าย 9.9 (ต้องทบประมาณ 3.5 เท่าเพื่อให้ครอบคลุมทุน)
    # รอบ 1=1, รอบ 2=4, รอบ 3=14, รอบ 4=48, รอบ 5=165 (โดยประมาณ)
    multipliers = [1, 4, 14, 48, 165] 
    
    for i in range(1, 6):
        bet_per_num = base_bet * multipliers[i-1]
        total_bet_this_round = bet_per_num * 7
        total_cost_accumulated = total_bet_this_round + cumulative_loss
        
        income_if_win = bet_per_num * profit_rate
        net_profit = income_if_win - total_cost_accumulated
        
        money_plan.append({
            "รอบ": i,
            "ตัวละ": f"{bet_per_num:,.0f}",
            "ทุนรวมสะสม": f"{total_cost_accumulated:,.0f}",
            "กำไรสุทธิ": f"{net_profit:,.1f}"
        })
        cumulative_loss += total_bet_this_round
    
    st.table(pd.DataFrame(money_plan))
    st.caption("*(กำไรสุทธิ คือหักทุนรอบนี้และทุนที่เสียไปก่อนหน้าทั้งหมดแล้ว)")

# --- ส่วนหน้าจอหลัก: วิเคราะห์เลข ---
history = raw_input.split()

if history:
    try:
        results = [n.zfill(2) for n in history]
        last_num = results[-1]
        last_unit = int(last_num) % 10
        
        # สูตรปัก 7 ตัว (บวกเดินหน้า 1-7)
        predict = [(last_unit + i) % 10 for i in range(1, 8)]
        predict.sort()

        st.subheader(f"📍 เลขเด่น 7 ตัวรอบถัดไป (จากผลล่าสุด: {last_num})")
        cols = st.columns(7)
        for i, num in enumerate(predict):
            cols[i].markdown(f"<div style='text-align: center; font-size: 40px; background-color: #2E7D32; border-radius: 10px; color: white; padding: 10px;'>{num}</div>", unsafe_allow_html=True)

        st.divider()

        st.subheader("📊 ตารางเช็คความแม่นยำย้อนหลัง")
        analysis_list = []
        wins = 0
        for i in range(len(results) - 1):
            curr_u = int(results[i]) % 10
            p_range = [(curr_u + j) % 10 for j in range(1, 8)]
            actual_u = int(results[i+1]) % 10
            is_win = actual_u in p_range
            if is_win: wins += 1
            analysis_list.append({
                "งวดที่": i + 1, "ผลออก": results[i], 
                "เลขที่ทำนาย": ", ".join(map(str, sorted(p_range))),
                "ผลจริง": results[i+1], "สถานะ": "✅ เข้า" if is_win else "❌ หลุด"
            })

        if analysis_list:
            df = pd.DataFrame(analysis_list)
            st.dataframe(df, use_container_width=True)
            win_rate = (wins / len(analysis_list)) * 100
            st.success(f"📈 อัตราความแม่นยำ: {win_rate:.2f}% (เข้า {wins}/{len(analysis_list)})")

    except Exception:
        st.error("กรุณากรอกข้อมูลตัวเลขให้ถูกต้อง")
else:
    st.info("กรอกเลขย้อนหลังที่ด้านซ้าย")