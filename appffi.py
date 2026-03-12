import streamlit as st
import matplotlib.pyplot as plt

st.title("AI Financial Advisor")

st.write("Enter your financial details")

# Inputs
age = st.slider("Age",18,60,25)
income = st.slider("Monthly Income",10000,200000,50000)
expenses = st.slider("Monthly Expenses",5000,150000,20000)
savings = st.slider("Current Savings",0,500000,20000)
risk = st.selectbox("Risk Tolerance",["Low","Medium","High"])
horizon = st.slider("Investment Horizon (years)",1,30,10)

# Derived metrics
savings_rate = (income-expenses)/income
emergency_months = savings/expenses if expenses>0 else 0

# Financial health score
score = 0

if savings_rate > 0.20:
    score += 40
elif savings_rate > 0.10:
    score += 20

if emergency_months >= 6:
    score += 40
elif emergency_months >= 3:
    score += 20

if age < 35:
    score += 20

# Output
if st.button("Analyze Finances"):

    st.subheader("Financial Health Score")
    st.write(score,"/100")

    st.subheader("Savings Rate")
    st.write(round(savings_rate*100,2),"%")

    st.subheader("Emergency Fund")
    st.write(round(emergency_months,2),"months")

    # Investment allocation
    if risk=="Low":
        portfolio = {"Bonds":50,"Index Funds":30,"Gold":20}

    elif risk=="Medium":
        portfolio = {"Stocks":50,"Index Funds":30,"Bonds":20}

    else:
        portfolio = {"Stocks":70,"Index Funds":20,"Crypto":10}

    st.subheader("Recommended Portfolio")

    labels = list(portfolio.keys())
    values = list(portfolio.values())

    fig, ax = plt.subplots()
    ax.pie(values,labels=labels,autopct='%1.1f%%')
    ax.set_title("Investment Allocation")

    st.pyplot(fig)

    # Advice
    st.subheader("Advice")

    if savings_rate < 0.20:
        st.warning("Try to save at least 20% of your income.")

    if emergency_months < 6:
        st.warning("Build an emergency fund covering 6 months of expenses.")

    if score > 70:
        st.success("Your financial health is strong. Focus on investing.")