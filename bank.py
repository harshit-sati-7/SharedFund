
import bankAccount
import json


BankAccount=bankAccount.BankAccount


class Bank:
    

    trans=[]
    
    def alltra(self):
        try:
            
            with open("transRec.json","r") as f:
                    data=json.load(f)
            self.readfromjson()
            selected=self.selected()  
            found=False
            masked_acc_no = "X" * 6 + selected.acc_no[-4:]
            for value in data:
                
                if value["Account_NO"] == masked_acc_no:
                    found=True
                    print("-" * 55)
                    print(f"Transaction ID : {value['Transaction_id']}")
                    print(f"Account Number : {value['Account_NO']}")
                    print(f"Type           : {value['Type']}")
                    print(f"Amount         : ₹{value['Amount']:.2f}")
                    print(f"Status         : {value['status']}")
                    print(f"Date & Time    : {value['time']}")  
            if not found:
                print("\n No Record Found \n")
                       
        except FileNotFoundError:
            print("NO Data found \n")            
    
            
    
    def create_account(self,name,acc_no,balance,pin):
        account=BankAccount()
        res=account.account_Create(name,acc_no,balance,pin)
        if res=="Success":
            self.save()
        return res


    def selected(self,ch):
        l=BankAccount.acc_list    
        if len(l)>0:
           
            if(ch>=0 and ch<len(l)):
                return l[ch]

        else:
            return None




    def transfer_money(self):
        self.readfromjson()
        if len(BankAccount.acc_list) < 2:
            print("Not enough accounts")
            return
        l=BankAccount().acc_list
        for i in range(len(l)):
            print(l[i].name)
                
        ch=int(input("choose account : "))
        if(ch>0 and ch<=len(l)):
            selected=l[ch-1]
            
            selected.transfer()
            self.save()
            self.trans_rec_file(selected)
            
        
    def delete(self):
       
        self.readfromjson()
        if len(BankAccount.acc_list)==0:
            print("No accounts available")
            return
        
        val=int(input("Select the account to delete: "))
        if(val<1 or val>len(BankAccount.acc_list)):
            print("Invalid selection")
        else:
            
            acc=BankAccount.acc_list[val-1]
           
            if acc.checkPin():
               BankAccount.acc_list.pop(val-1)
               self.save()
               print("Account deleted succesfully")
            else:
                print("Account deletion failed")    

               
    def save(self):

        l = [acc.todic() for acc in BankAccount.acc_list]

        with open("file.json","w") as f:
                json.dump(l,f,indent=4)
        

    def readfromjson(self):
        BankAccount.acc_list.clear()
        try:
            with open("file.json","r") as f:
                l=json.load(f)
            BankAccount.acc_list.clear()

            for i in l:
                acc=BankAccount()
                acc.name=i['name']
                acc.acc_no=i['acc_no']
                acc.balance=i['balance']
                acc.restore_pin(i['Hash_PIN'],i['Salt'])
                
                BankAccount.acc_list.append(acc)
                
            return BankAccount.acc_list     
        except FileNotFoundError:
            return []

       
    def withdraw(self,draw,selected_account):

        if selected_account is None:
            return "NO Account"
        
        
    
        
        res=selected_account.withdraw(draw)
        if res=="Success":
            self.save()
            self.trans_rec_file(selected_account)
            
        return res    
                
            
    
    def deposite(self,depo,selected_account):
        
        self.type="deposit"
        if selected_account is None:
            return "No account to deoposit"
        
        
        res=selected_account.deposite(depo)
            
           
        if res=="Success":
            self.save()
            self.trans_rec_file(selected_account)
        
        return res
            
         
            
    def trans_rec_file(self,selected):
        try:
            
            with open("transRec.json","r") as f:
                data=json.load(f)
            
           
            print("\n========== TRANSACTION HISTORY ==========")

            masked_acc_no = "X" * 6 + selected.acc_no[-4:]

            transactions=[
                value for value in data
                if value["Account_NO"] == masked_acc_no
            ]
            
            if transactions:
                
                value=transactions[-1] 
                print("-" * 55)
                print(f"Transaction ID : {value['Transaction_id']}")
                print(f"Account Number : {value['Account_NO']}")
                print(f"Type           : {value['Type']}")
                print(f"Amount         : ₹{value['Amount']:.2f}")
                print(f"Status         : {value['status']}")
                print(f"Date & Time    : {value['time']}")  
                
                return transactions
            else:
                print("NO record found \n")

        except FileNotFoundError as e:
            print(e)  
            
        return transactions    


B=Bank()




if __name__=="__main__":
    while True:
        try:
            print("\n 1.Create Account \n 2.Withdraw Money \n 3.Transfer Money \n 4. show accounts details \n 5. Deposit Money \n 6.Delete account\n 7.All Transaction Details \n")
            
            ch = int(input("Enter option (1-6): "))
            print("DEBUG: Your input is", repr(ch))
            
            if ch==1:
                B.create_account()
                    
            elif ch==2:
                B.readfromjson()
                B.withdraw()
            elif ch==3:
                B.transfer_money()
        
            
            elif ch==4:
                
                B.readfromjson()
            elif ch==5:
                B.readfromjson()
                B.deposite()    
            elif ch==6:
                B.delete()
            
            elif ch==7:
                B.alltra()
            else:
                break
                            
        except KeyboardInterrupt:
            print("Terminated without completion \n")  
            break  
        except ValueError:
            print("ValueError ")
            break