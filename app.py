import streamlit as st
import sqlite3

conn=sqlite3.connect("expenses.db",check_same_thread=False)
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS expenses(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,amount REAL,category TEXT)")
conn.commit()

st.title("Expense Tracker")
st.write("Manage Your Daily Expenses")

name=st.text_input("Expense Name")
amount=st.number_input("Amount",min_value=0.0)
category=st.selectbox("Category",["Food","Travel","Shopping","Education","Other"])

if st.button("Add Expense"):
 if name and amount>0:
  cursor.execute("INSERT INTO expenses(name,amount,category) VALUES(?,?,?)",(name,amount,category))
  conn.commit()
  st.success("Expense Added Successfully!")
 else:
  st.error("Enter valid details")

st.subheader("All Expenses")
cursor.execute("SELECT * FROM expenses")
records=cursor.fetchall()
st.dataframe(records)

cursor.execute("SELECT SUM(amount) FROM expenses")
total=cursor.fetchone()[0] or 0
st.metric("Total Expenses",total)

conn.close()
