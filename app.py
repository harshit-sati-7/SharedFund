import streamlit as st
from bank import Bank 
import json


B=Bank()

st.set_page_config(
    page_title="Bank Management",
    layout="wide",
    
)





st.markdown("""
<style>


section[data-testid="stSidebar"] h1 {
    font-size: 25px !important;
    font-weight: 750 !important;
    letter-spacing: 0.2px;
}

/* Sidebar caption */
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    font-size: 15px !important;
    color: #9CA3AF !important;
}

/* Navigation options */
section[data-testid="stSidebar"] div[role="radiogroup"] label {
    padding: 10px  10px !important;
    border-radius: 8px !important;
}

/* Navigation text */
section[data-testid="stSidebar"] div[role="radiogroup"] label p {
    font-size: 17px !important;
    font-weight: 600 !important;
}

/* Hover effect */
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background-color: rgba(128, 128, 128, 0.12);
}

</style>
""", unsafe_allow_html=True)

total_balance=0
total_transaction=0


try:
    with open("file.json","r") as f:
        data=json.load(f)
        for i in data:
            total_balance+=i['balance']
   
        
except FileNotFoundError:
    st.write("No account Yet")
except json.JSONDecodeError:
    pass       
    
try:
    with open("trans.json","r") as f2:
        trans_data=json.load(f2)
            
        total_transaction+=len(trans_data)
except json.JSONDecodeError:
    pass
except FileNotFoundError:
    pass    

format_fun=lambda i: accounts[i].name
accounts=B.readfromjson()






st.title("Bank")

st.write("Welcome to the banking portal.")


st.sidebar.title("Bank Navigation")


selected_page=st.sidebar.radio("Banking agent",
                [ "Dashboard","Account_create","Withdraw","Deposit","Show Details","Delete Account","All Transaction"])


import bankAccount
BankAccount=bankAccount.BankAccount
listo=BankAccount.acc_list
   

if selected_page=="Dashboard":
    col1,col2,col3=st.columns(3)
    with col1:
        st.metric("Total Accounts",len(listo))
    
    with col2:
        st.metric("Total Balance  ₹ ",total_balance)

    with col3:
        st.metric("Total Transactions",total_transaction)        



if selected_page=="Account_create":
    with st.form("Account details submition"):
        acc=st.text_input("Account Holder Name")
        acc_no=st.text_input("Account No ")
        acc_balance=st.number_input("Balance",min_value=0.0)
        create_Pin=st.text_input("Enter Pin",type="password",max_chars=4)
        confirm_Pin=st.text_input("Enter Pin again",type="password",max_chars=4)
        sub=st.form_submit_button("Submit")
        
        
        
        if sub:
            if not acc.strip() or not acc_no.strip() or not create_Pin or not confirm_Pin:
                st.error("Fill all fields")
                
            elif not len(acc.strip())>2 :
                st.error("Enter valid name only")  
                
            elif not len(acc_no)==10 or not acc_no.isdigit():
                st.error("Account number must 10 digit")
            
            elif not len(create_Pin) ==4 or not create_Pin.isdigit():
                st.error("4-digit pin only")

            elif not create_Pin==confirm_Pin:
            
                st.error("Incorrect PIN")
            else:
                res=B.create_account(acc,acc_no,acc_balance,create_Pin)
                if res=="Success":
                    st.success("Account Created Succesfully")
                elif res=="Limit Reached":
                    st.error("You can't create more than 5 accounts")
                else:
                    st.error("Invalid details or account number already exists")
                    
               
  
    
elif selected_page=="Withdraw":
    with st.form("Withdraw Amount"):
        if not accounts:
            st.write("No accounts available")
        else:
            selected_index=st.selectbox(
                            "Choose Account",
                            options=range(len(accounts)),
                            format_func=format_fun
                        )
            selected_account=B.selected(selected_index)
            amount=st.number_input("Balance",min_value=50,step=100)
            check_Pin=st.text_input("Enter Pin",type="password",max_chars=4)
           

        sub=st.form_submit_button("Withdraw")
        
        if sub:
            res=selected_account.checkPin(check_Pin)
            if res:
                if amount>selected_account.balance:
                    st.error("Insufficient Balance")
                else:
                    value=B.withdraw(amount,selected_account)
                    if value=="Success":
                        st.write("Withdraw ₹",amount)
                        st.write("Remaining balance: ₹",selected_account.balance)
                    elif value == "Insufficient Balance":
                        st.error("Insufficient Balance")
            else:
                st.error("Incorrect PIN")        
    
    
    
elif selected_page=="Deposit":
        with st.form("Deposit Amount"):
              if not accounts:
                  st.write("No accounts available")
              else:
                  selected_index=st.selectbox(
                                  "Choose Account",
                                  options=range(len(accounts)),
                                  format_func=format_fun
                              )
                  selected_account=B.selected(selected_index)
                  amount=st.number_input("Balance",min_value=50,step=100)
                  check_Pin=st.text_input("Enter Pin",type="password",max_chars=4)
                 
      
              sub=st.form_submit_button("Withdraw")
              
              if sub:
                  res=selected_account.checkPin(check_Pin)
                  if res:
                      if amount>100000:
                          st.error("Can't deposit such large Amount")
                      else:
                          value=B.deposite(amount,selected_account)
                          if value=="Success":
                              st.write("Deposit ₹",amount)
                              st.write("Remaining balance: ₹",selected_account.balance)
                          else:
                              st.error("Something went wrong")  
                  else:
                      st.error("Incorrect PIN")        
          
    
elif selected_page=="Show Details":
    
    if not accounts:
        st.write("No data available")
        
    else:
        selected_index=st.selectbox(
            "Choose Account",
            options=range(len(accounts)),
            format_func=format_fun
        )
        selected_account=B.selected(selected_index)
    
        if selected_account:
        
            st.write("Account_Holder_Name: ",selected_account.name)
            st.write("Account no :","X" * 6 + selected_account.acc_no[-4:])
            st.write("Balance: ",selected_account.balance)
        else:
            st.info("No account yet")
            
            
    
  
elif selected_page=="All Transaction":
    st.write("Show transactions ")    
elif selected_page=="Delete Account":
    st.write("Delete account")