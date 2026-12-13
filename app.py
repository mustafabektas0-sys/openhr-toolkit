import streamlit as st
import pandas as pd

from src.calculations import calculate_overtime_hours

st.set_page_config(page_title="OpenHR Toolkit", page_icon="👥", layout="wide")

st.title("OpenHR Toolkit")
st.caption("İnsan Kaynakları ve Puantaj Araçları · İlk prototip")

st.warning(
    "Bu sürüm deneme amaçlıdır. Gerçek çalışan verisi girmeyin. "
    "Bordro, SGK veya mevzuat hesabı için kullanılmaz."
)

employees = pd.DataFrame(
    [
        {"employee_id": "DEMO-001", "name": "Örnek Personel 1", "department": "Üretim"},
        {"employee_id": "DEMO-002", "name": "Örnek Personel 2", "department": "Bakım"},
        {"employee_id": "DEMO-003", "name": "Örnek Personel 3", "department": "İdari İşler"},
    ]
)

tab1, tab2 = st.tabs(["Personel Listesi", "Günlük Puantaj"])

with tab1:
    st.subheader("Örnek personel kayıtları")
    st.dataframe(employees, use_container_width=True, hide_index=True)

with tab2:
    st.subheader("Günlük çalışma kaydı")
    col1, col2, col3 = st.columns(3)
    with col1:
        employee = st.selectbox(
            "Personel",
            employees["employee_id"].tolist(),
            format_func=lambda x: employees.loc[employees.employee_id == x, "name"].iloc[0],
        )
    with col2:
        work_date = st.date_input("Çalışma tarihi")
    with col3:
        standard_hours = st.number_input(
            "Günlük standart süre (saat)", min_value=1.0, max_value=24.0,
            value=7.5, step=0.5
        )

    worked_hours = st.number_input(
        "Fiili çalışma süresi (saat)", min_value=0.0, max_value=24.0,
        value=8.0, step=0.5
    )

    overtime = calculate_overtime_hours(worked_hours, standard_hours)
    st.metric("Hesaplanan günlük fazla süre", f"{overtime:.2f} saat")

    record = {
        "employee_id": employee,
        "work_date": work_date.isoformat(),
        "worked_hours": worked_hours,
        "standard_hours": standard_hours,
        "overtime_hours": overtime,
    }
    df = pd.DataFrame([record])
    st.download_button(
        "Kaydı CSV olarak indir",
        data=df.to_csv(index=False).encode("utf-8-sig"),
        file_name="openhr_puantaj_ornek.csv",
        mime="text/csv",
    )
