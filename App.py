import streamlit as st
import sqlite3 as sq

conn = sq.connect("Student.db")
cursor = sq.Cursor(conn)
cursor.execute("create table if not exists Std(id INTEGER primary key autoincrement,name text,sub1 int,sub2 int,sub3 int,sub4 int,sub5 int,sub6 int,sub7 int,total int,avg int)")
conn.commit()

st.title("Students marks management")
name = st.text_input("Enter student name ")
sub1 = st.number_input("Enter telugu marks")
sub2 = st.number_input("Enter hindi marks")
sub3 = st.number_input("Enter english marks")
sub4 = st.number_input("Enter maths marks")
sub5 = st.number_input("Enter physics marks")
sub6 = st.number_input("Enter biology marks")
sub7 = st.number_input("Enter social marks")

total = sub1 + sub2 +sub3 + sub4 +sub5 +sub6 +sub7
avg = total/7

#inserting records
if st.button("save "):
    cursor.execute("insert into Std(name,sub1,sub2,sub3,sub4,sub5,sub6,sub7,total,avg)values(?,?,?,?,?,?,?,?,?,?)",(name,sub1,sub2,sub3,sub4,sub5,sub6,sub7,total,avg))
    conn.commit()
    st.success("1 record inserted")

#retrieving the data
if st.button("view details"):
    cursor.execute("select * from Std")
    data = cursor.fetchall()
    st.dataframe(data,column_config={"0":"id","1":"name","2":"telugu","3":"hindi","4":"english","5":"maths","6":"physics","7":"biology","8":"social","9":"total","10":"average"})

#deleting the table 
if st.button("Drop"):
    cursor.execute("drop table Std")
    st.success("table deleted successfully")