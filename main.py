import streamlit as st

india_data = {"Andhra Pradesh": ["18.28%", "Papikonda National Park"],
    "Arunachal Pradesh": ["79.33%", "Namdapha National Park"],
    "Assam": ["36.11%", "Kaziranga National Park"],
    "Bihar": ["7.84%", "Valmiki National Park"],
    "Chhattisgarh": ["41.21%", "Indravati National Park"],
    "Goa": ["73.41%", "Bhagwan Mahavir (Mollem) National Park"],
    "Gujarat": ["7.57%", "Gir National Park"],
    "Haryana": ["3.63%", "Sultanpur National Park"],
    "Himachal Pradesh": ["27.73%", "Great Himalayan National Park"],
    "Jharkhand": ["29.76%", "Betla National Park"],
    "Karnataka": ["20.19%", "Bandipur National Park"],
    "Kerala": ["54.42%", "Periyar National Park"],
    "Madhya Pradesh": ["25.14%", "Kanha National Park"],
    "Maharashtra": ["16.50%", "Tadoba Andhari National Park"],
    "Manipur": ["74.34%", "Keibul Lamjao National Park"],
    "Meghalaya": ["76.00%", "Nokrek National Park"],
    "Mizoram": ["84.53%", "Murlen National Park"],
    "Nagaland": ["73.90%", "Intanki National Park"],
    "Odisha": ["33.50%", "Simlipal National Park"],
    "Punjab": ["3.67%", "Harike Wetland"],
    "Rajasthan": ["4.87%", "Ranthambore National Park"],
    "Sikkim": ["47.11%", "Khangchendzonga National Park"],
    "Tamil Nadu": ["20.31%", "Mudumalai National Park"],
    "Telangana": ["18.93%", "Kasu Brahmananda Reddy National Park"],
    "Tripura": ["73.64%", "Clouded Leopard National Park"],
    "Uttar Pradesh": ["6.15%", "Dudhwa National Park"],
    "Uttarakhand": ["45.44%", "Jim Corbett National Park"],
    "West Bengal": ["19.05%", "Sundarbans National Park"],
    "Andaman And Nicobar": ["81.75%", "Mahatma Gandhi Marine National Park"],
    "Jammu And Kashmir": ["39.66%", "Dachigam National Park"],
    "Ladakh": ["1.35%", "Hemis National Park"],
    "Delhi": ["13.15%", "Asola Bhatti Wildlife Sanctuary"]  }

st.title("Digital Analysis of Indian Forest Conservation")

# Instead of input(), use a dropdown or text box
state = st.selectbox("Select a State", list(india_data.keys()))

if state:
    details = india_data[state]
    st.subheader(f"Details for {state}:")
    st.write(f"**Forest Cover:** {details[0]}")
    st.write(f"**National Park:** {details[1]}")
