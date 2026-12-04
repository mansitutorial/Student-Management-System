
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Management", page_icon="🎓")

st.title("🎓 Student Management System")
st.write("Manage Student Records using CRUD Operations")

# Initialize student records
if "students" not in st.session_state:
    st.session_state.students = []

# Create DataFrame
def get_data():
    return pd.DataFrame(st.session_state.students,
                        columns=["ID", "Name", "Age", "Course"])

# CRUD Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "Create", "Read", "Update", "Delete"
])

# CREATE
with tab1:
    st.subheader("Add New Student")

    with st.form("add_student"):
        sid = st.number_input("Student ID", min_value=1, step=1)
        name = st.text_input("Student Name")
        age = st.number_input("Age", min_value=1, max_value=100, step=1)
        course = st.text_input("Course")

        submit = st.form_submit_button("Add Student")

        if submit:
            if not name.strip() or not course.strip():
                st.error("Please enter all details!")
            elif any(s["ID"] == sid for s in st.session_state.students):
                st.error("Student ID already exists!")
            else:
                st.session_state.students.append({
                    "ID": int(sid),
                    "Name": name,
                    "Age": int(age),
                    "Course": course
                })
                st.success("Student added successfully!")

# READ
with tab2:
    st.subheader("View Student Records")

    df = get_data()

    if not df.empty:
        st.dataframe(df, use_container_width=True)
        st.write("Total Students:", len(df))
    else:
        st.info("No student records found.")

# UPDATE
with tab3:
    st.subheader("Update Student Details")

    if st.session_state.students:
        student_ids = [s["ID"] for s in st.session_state.students]

        selected_id = st.selectbox("Select Student ID", student_ids)

        with st.form("update_student"):
            new_name = st.text_input("New Name")
            new_age = st.number_input(
                "New Age", min_value=1, max_value=100, step=1
            )
            new_course = st.text_input("New Course")

            update = st.form_submit_button("Update Student")

            if update:
                if not new_name.strip() or not new_course.strip():
                    st.error("Please enter all details!")
                else:
                    for student in st.session_state.students:
                        if student["ID"] == selected_id:
                            student["Name"] = new_name
                            student["Age"] = int(new_age)
                            student["Course"] = new_course

                    st.success("Student updated successfully!")
    else:
        st.info("No records available to update.")

# DELETE
with tab4:
    st.subheader("Delete Student Record")

    if st.session_state.students:
        student_ids = [s["ID"] for s in st.session_state.students]

        delete_id = st.selectbox("Select Student ID to Delete", student_ids)

        if st.button("Delete Student"):
            st.session_state.students = [
                s for s in st.session_state.students
                if s["ID"] != delete_id
            ]
            st.success("Student deleted successfully!")
    else:
        st.info("No records available to delete.")
