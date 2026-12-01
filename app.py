import datetime
import html
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="SEEMA AUTOMOBILES - Challan Generator",
    page_icon="🧾",
    layout="wide",
)

# Default header details from your challan (editable in sidebar/form if needed)
DEFAULT_GSTIN = "09BJOPC9163N1ZG"
DEFAULT_MOBILES = "8052751476, 9451179688"
DEFAULT_FIRM = "SEEMA AUTOMOBILES"
DEFAULT_ADDRESS = "Khajuria Road, Near Basahi Mod, Sampurna Nagar,-Kheri(U.P.) 262904"

st.title("SEEMA AUTOMOBILES — Challan Entry & Instant Print")

# --- INPUT FORM ---
with st.form("challan_form", clear_on_submit=False):
    st.subheader("1. Challan & Customer Details")
    c1, c2, c3 = st.columns([1, 1, 1.2])
    with c1:
        s_no = st.text_input("S. No.-", value="76")
    with c2:
        challan_date = st.date_input("Date", value=datetime.date.today())
    with c3:
        payment_mode = st.radio(
            "Payment Type",
            options=["Finance", "Cash"],
            horizontal=True,
            index=0,
        )

    c4, c5 = st.columns([1.4, 1])
    with c4:
        customer_name = st.text_input("Name", placeholder="Customer full name")
    with c5:
        relation_type = st.selectbox("S/o, D/o, W/o", ["S/o", "D/o", "W/o"])
        relative_name = st.text_input(f"{relation_type} Name", placeholder="Parent / Spouse name")

    address = st.text_input("Address", placeholder="Village / Mohalla, Post, Tehsil, Dist.")
    mob_no = st.text_input("Mob No.", placeholder="10-digit mobile number")

    st.subheader("2. Vehicle & Finance Details")
    v1, v2, v3 = st.columns(3)
    with v1:
        model = st.text_input("Model", placeholder="e.g., TVS Apache / Raider / Jupiter")
    with v2:
        colour = st.text_input("Colour", placeholder="e.g., Matte Black / Red")
    with v3:
        key_no = st.text_input("Key No.", placeholder="Key number")

    v4, v5, v6 = st.columns(3)
    with v4:
        chassis_no = st.text_input("Chassis No.", placeholder="Chassis number")
    with v5:
        engine_no = st.text_input("Engine No.", placeholder="Engine number")
    with v6:
        battery_no = st.text_input("Battery No.", placeholder="Battery number")

    f1, f2 = st.columns(2)
    with f1:
        finance_amt_dp = st.text_input("Finance / Amt Dp.", placeholder="e.g., 25,000 or Finance Amt / DP")
    with f2:
        financier_company = st.text_input("Financier Company", placeholder="e.g., TVS Credit / Shriram / Cash")

    st.subheader("3. Amount Details")
    a1, a2 = st.columns(2)
    with a1:
        amount = st.text_input("AMOUNT", placeholder="Enter amount (e.g., 85,000)")
    with a2:
        total_amount = st.text_input("TOTAL", placeholder="Enter total (defaults to AMOUNT if left blank)")

    submitted = st.form_submit_button("Generate Challan Preview", type="primary")

# Store latest challan data in session_state so it stays ready to print
if submitted or "challan_data" not in st.session_state:
    final_total = total_amount.strip() if total_amount.strip() else amount.strip()
    st.session_state.challan_data = {
        "s_no": s_no.strip(),
        "date_str": challan_date.strftime("%d/%m/%Y"),
        "name": customer_name.strip(),
        "rel_type": relation_type,
        "rel_name": relative_name.strip(),
        "address": address.strip(),
        "mob_no": mob_no.strip(),
        "model": model.strip(),
        "colour": colour.strip(),
        "chassis_no": chassis_no.strip(),
        "engine_no": engine_no.strip(),
        "battery_no": battery_no.strip(),
        "key_no": key_no.strip(),
        "finance_amt_dp": finance_amt_dp.strip(),
        "financier_company": financier_company.strip(),
        "payment_mode": payment_mode,
        "amount": amount.strip(),
        "total": final_total,
    }

d = st.session_state.challan_data

# Escape user text safely for HTML embedding
esc = lambda x: html.escape(x) if x else ""

finance_box = "☑" if d["payment_mode"] == "Finance" else "☐"
cash_box = "☑" if d["payment_mode"] == "Cash" else "☐"
rel_display = f"{esc(d['rel_type'])}. {esc(d['rel_name'])}" if d["rel_name"] else f"{esc(d['rel_type'])}, D/o, W/o."

challan_html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
  * {{
    box-sizing: border-box;
    font-family: "Times New Roman", Georgia, serif;
  }}
  body {{
    margin: 0;
    padding: 16px;
    background: #f5f5f5;
    display: flex;
    flex-direction: column;
    align-items: center;
  }}
  .toolbar {{
    width: 100%;
    max-width: 780px;
    display: flex;
    justify-content: flex-end;
    margin-bottom: 12px;
  }}
  .print-btn {{
    background-color: #1f4e79;
    color: #ffffff;
    border: none;
    padding: 10px 22px;
    font-size: 15px;
    font-family: Arial, sans-serif;
    font-weight: bold;
    border-radius: 6px;
    cursor: pointer;
  }}
  .print-btn:hover {{
    background-color: #163857;
  }}
  .challan-sheet {{
    width: 100%;
    max-width: 780px;
    background: #fff;
    border: 2px solid #111;
    padding: 18px 24px 22px 24px;
    color: #111;
  }}
  .top-meta {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    font-size: 13px;
    font-weight: bold;
    margin-bottom: 4px;
  }}
  .top-center {{
    text-decoration: underline;
    font-size: 15px;
    letter-spacing: 1px;
  }}
  .top-right {{
    text-align: right;
    line-height: 1.25;
  }}
  .header-main {{
    text-align: center;
    margin-bottom: 14px;
    border-bottom: 1.5px solid #111;
    padding-bottom: 8px;
  }}
  .firm-name {{
    font-size: 30px;
    font-weight: 900;
    letter-spacing: 1.5px;
    display: inline-block;
  }}
  .tvs-badge {{
    display: inline-block;
    margin-left: 8px;
    padding: 1px 6px;
    border: 1.5px solid #111;
    font-family: Arial, sans-serif;
    font-size: 13px;
    font-weight: 900;
    vertical-align: middle;
  }}
  .firm-addr {{
    font-size: 14px;
    margin-top: 3px;
    font-weight: 600;
  }}
  .sno-date-row {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 10px;
    font-size: 16px;
  }}
  .sno-val {{
    font-family: "Courier New", monospace;
    font-size: 20px;
    font-weight: bold;
    margin-left: 10px;
    padding: 0 8px;
  }}
  .main-grid {{
    display: flex;
    gap: 14px;
    align-items: stretch;
  }}
  .left-fields {{
    flex: 1;
  }}
  .right-amount-box {{
    width: 195px;
    border: 1.5px solid #111;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .amt-header {{
    text-align: center;
    font-weight: bold;
    font-size: 15px;
    border-bottom: 1.5px solid #111;
    padding: 6px 4px;
    letter-spacing: 0.5px;
  }}
  .amt-body {{
    flex: 1;
    padding: 12px 10px;
    font-size: 17px;
    font-weight: bold;
    text-align: center;
    word-break: break-word;
  }}
  .amt-total-row {{
    border-top: 1.5px solid #111;
    padding: 7px 8px;
    font-size: 15px;
    font-weight: bold;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .field-row {{
    display: flex;
    align-items: baseline;
    margin-bottom: 9px;
    font-size: 15.5px;
  }}
  .field-label {{
    white-space: nowrap;
    margin-right: 6px;
  }}
  .field-val {{
    flex: 1;
    border-bottom: 1.5px dotted #222;
    min-height: 20px;
    padding: 0 6px;
    font-weight: bold;
    font-size: 15.5px;
  }}
  .rel-part {{
    white-space: nowrap;
    margin-left: 8px;
    font-size: 14.5px;
  }}
  .mode-row {{
    margin-top: 14px;
    font-size: 17px;
    font-weight: bold;
    display: flex;
    gap: 28px;
    align-items: center;
  }}
  .footer-sign {{
    margin-top: 44px;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    font-size: 15.5px;
    font-weight: bold;
  }}
  @media print {{
    @page {{
      size: A4 portrait;
      margin: 10mm;
    }}
    body {{
      background: #fff;
      padding: 0;
    }}
    .no-print {{
      display: none !important;
    }}
    .challan-sheet {{
      max-width: 100%;
      border: 1.5px solid #000;
    }}
  }}
</style>
</head>
<body>
  <div class="toolbar no-print">
    <button class="print-btn" onclick="window.print()">🖨️ Print Challan</button>
  </div>

  <div class="challan-sheet" id="challan">
    <div class="top-meta">
      <div>GSTIN NO.-{DEFAULT_GSTIN}</div>
      <div class="top-center">CHALLAN</div>
      <div class="top-right">
        Mob.-{DEFAULT_MOBILES.split(",")[0].strip()}<br>
        {DEFAULT_MOBILES.split(",")[1].strip()}
      </div>
    </div>

    <div class="header-main">
      <div>
        <span class="firm-name">{DEFAULT_FIRM}</span>
        <span class="tvs-badge">TVS</span>
      </div>
      <div class="firm-addr">{DEFAULT_ADDRESS}</div>
    </div>

    <div class="sno-date-row">
      <div>
        <span class="field-label">S. No.-</span>
        <span class="sno-val">{esc(d["s_no"])}</span>
      </div>
      <div>
        <span class="field-label">Date</span>
        <span class="field-val" style="display:inline-block; min-width:130px; text-align:center;">{esc(d["date_str"])}</span>
      </div>
    </div>

    <div class="main-grid">
      <div class="left-fields">
        <div class="field-row">
          <span class="field-label">Name</span>
          <span class="field-val">{esc(d["name"])}</span>
          <span class="rel-part">{rel_display}</span>
        </div>

        <div class="field-row">
          <span class="field-label">Address</span>
          <span class="field-val">{esc(d["address"])}</span>
        </div>

        <div class="field-row">
          <span class="field-label">Mob No.</span>
          <span class="field-val">{esc(d["mob_no"])}</span>
        </div>

        <div class="field-row">
          <span class="field-label">Model</span>
          <span class="field-val">{esc(d["model"])}</span>
        </div>

        <div class="field-row">
          <span class="field-label">Colour</span>
          <span class="field-val">{esc(d["colour"])}</span>
        </div>

        <div class="field-row">
          <span class="field-label">Chassis No.</span>
          <span class="field-val">{esc(d["chassis_no"])}</span>
        </div>

        <div class="field-row">
          <span class="field-label">Engine No.</span>
          <span class="field-val">{esc(d["engine_no"])}</span>
        </div>

        <div class="field-row">
          <span class="field-label">Battery No.</span>
          <span class="field-val">{esc(d["battery_no"])}</span>
        </div>

        <div class="field-row">
          <span class="field-label">Key No.</span>
          <span class="field-val">{esc(d["key_no"])}</span>
        </div>

        <div class="field-row">
          <span class="field-label">Finance / Amt Dp.</span>
          <span class="field-val">{esc(d["finance_amt_dp"])}</span>
        </div>

        <div class="field-row">
          <span class="field-label">Financier Company</span>
          <span class="field-val">{esc(d["financier_company"])}</span>
        </div>

        <div class="mode-row">
          <span>Finance {finance_box}</span>
          <span>Cash {cash_box}</span>
        </div>
      </div>

      <div class="right-amount-box">
        <div>
          <div class="amt-header">AMOUNT</div>
          <div class="amt-body">{esc(d["amount"])}</div>
        </div>
        <div class="amt-total-row">
          <span>TOTAL</span>
          <span>{esc(d["total"])}</span>
        </div>
      </div>
    </div>

    <div class="footer-sign">
      <div>Customer's Signatue</div>
      <div>For:-{DEFAULT_FIRM}</div>
    </div>
  </div>
</body>
</html>
"""

st.subheader("3. Challan Preview & Print")
components.html(challan_html, height=760, scrolling=True)
