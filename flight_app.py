import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

# Set page configuration
st.set_page_config(
    page_title="SkyHigh Flights - Book Your Trip",
    page_icon="✈️",
    layout="wide"
)

# --- Data Setup ---
def load_data():
    # Outbound Flights: Hyderabad (HYD) -> Goa (GOI)
    outbound_data = {
        'Airline': ['IndiGo', 'SpiceJet', 'Air India', 'Vistara', 'AirAsia'],
        'Flight No': ['6E-554', 'SG-332', 'AI-889', 'UK-992', 'I5-774'],
        'Departure': ['06:00 AM', '09:30 AM', '01:15 PM', '04:45 PM', '08:20 PM'],
        'Duration': ['1h 15m', '1h 20m', '1h 10m', '1h 25m', '1h 15m'],
        'Price': [3500, 3200, 4100, 5500, 3800]
    }
    
    # Return Flights: Goa (GOI) -> Hyderabad (HYD)
    return_data = {
        'Airline': ['IndiGo', 'AirAsia', 'SpiceJet', 'Vistara', 'IndiGo'],
        'Flight No': ['6E-221', 'I5-332', 'SG-998', 'UK-112', '6E-775'],
        'Departure': ['08:00 AM', '11:45 AM', '03:30 PM', '07:15 PM', '10:00 PM'],
        'Duration': ['1h 20m', '1h 15m', '1h 25m', '1h 10m', '1h 20m'],
        'Price': [3600, 3900, 3400, 5800, 4200]
    }
    
    df_outbound = pd.DataFrame(outbound_data)
    df_return = pd.DataFrame(return_data)
    return df_outbound, df_return

df_out, df_ret = load_data()

# --- UI Layout ---

# Header
st.title("✈️ SkyHigh Flights")
st.markdown("### Book your flights from Hyderabad (HYD) to Goa (GOI)")
st.markdown("---")

# Sidebar for Dates
st.sidebar.header("📅 Travel Dates")
dept_date = st.sidebar.date_input("Departure Date", datetime.now())
ret_date = st.sidebar.date_input("Return Date", datetime.now() + timedelta(days=2))

if ret_date < dept_date:
    st.sidebar.error("Return date cannot be before departure date!")

# Main Content
col1, col2 = st.columns(2)

# Function to format flight option for display
def format_option(row):
    return f"{row['Airline']} ({row['Flight No']}) - {row['Departure']} | ⏳ {row['Duration']} | ₹{row['Price']}"

# Outbound Selection
with col1:
    st.subheader("🛫 Hyderabad → Goa")
    st.write(f"**Date:** {dept_date.strftime('%d %b %Y')}")
    
    # Create a list of formatted strings for the radio button
    outbound_options = [format_option(row) for index, row in df_out.iterrows()]
    selected_out_str = st.radio("Select Outbound Flight:", outbound_options)
    
    # Find the selected row based on the string
    selected_out_index = outbound_options.index(selected_out_str)
    selected_out_flight = df_out.iloc[selected_out_index]

# Return Selection
with col2:
    st.subheader("🛬 Goa → Hyderabad")
    st.write(f"**Date:** {ret_date.strftime('%d %b %Y')}")
    
    return_options = [format_option(row) for index, row in df_ret.iterrows()]
    selected_ret_str = st.radio("Select Return Flight:", return_options)
    
    selected_ret_index = return_options.index(selected_ret_str)
    selected_ret_flight = df_ret.iloc[selected_ret_index]

st.markdown("---")

# Total Price Calculation
total_price = selected_out_flight['Price'] + selected_ret_flight['Price']

# Booking Section
st.subheader("💰 Booking Summary")

if st.button("Book Ticket 🎟️"):
    if ret_date < dept_date:
        st.error("Please correct the dates before booking.")
    else:
        st.success("🎉 Booking Confirmed! Have a safe trip.")
        
        # Summary Card
        with st.container():
            st.markdown("### 🧾 Ticket Details")
            
            c1, c2 = st.columns(2)
            
            with c1:
                st.info("**Outbound Flight**")
                st.write(f"**Airline:** {selected_out_flight['Airline']}")
                st.write(f"**Flight:** {selected_out_flight['Flight No']}")
                st.write(f"**Date:** {dept_date.strftime('%d %b %Y')}")
                st.write(f"**Time:** {selected_out_flight['Departure']}")
                st.write(f"**Price:** ₹{selected_out_flight['Price']}")
            
            with c2:
                st.info("**Return Flight**")
                st.write(f"**Airline:** {selected_ret_flight['Airline']}")
                st.write(f"**Flight:** {selected_ret_flight['Flight No']}")
                st.write(f"**Date:** {ret_date.strftime('%d %b %Y')}")
                st.write(f"**Time:** {selected_ret_flight['Departure']}")
                st.write(f"**Price:** ₹{selected_ret_flight['Price']}")
            
            st.markdown("---")
            st.metric(label="Total Amount Paid", value=f"₹{total_price}")

else:
    # Show live total before booking
    st.markdown(f"#### Total Estimate: **₹{total_price}**")
