
import json
import hashlib
import secrets
import hmac
import uuid

from datetime import datetime

class BankAccount():
    trans=[]
    acc_list=[]
    trans_rec=[]
    #for loading the transaction history for individual even after the refresh of page by user 
    def loadTrans(self):
        try:
            with open("trans.json", "r") as f:
                BankAccount.trans=json.load(f)

        except FileNotFoundError:
            BankAccount.trans=[]
    
    #for loading the transactions for bank even after the termination of app
    def loadRec(self):
            try:
                with open("transRec.json", "r") as f:
                    BankAccount.trans_rec=json.load(f)
    
            except FileNotFoundError:
                BankAccount.trans_rec=[]
        

    def hash(self):

        pinbyt=(self.__pin).encode("utf-8")
        salt=secrets.token_bytes(16)
        pin_hash=hashlib.pbkdf2_hmac(
            'sha256',
            pinbyt, 
            salt,
            600000
        )

        self.__salt = salt.hex()
        self.__pin_hash = pin_hash.hex()

    def validation(self):
        if( len(self.name.strip())<2) or (self.balance<0 )or (len(self.acc_no)!=10 or not self.acc_no.isdigit()):
            return False
        for acc in BankAccount.acc_list:
            if acc.acc_no == self.acc_no:
                print("Account Number already exists!! \n")
                return False    
        
        return True

    def check(self,val):
        if(val>0 and val<=len(self.acc_list)):
            return True
        else:
            return False

   
        
        
    def restore_pin(self, pin_hash,salt):
        self.__pin_hash=pin_hash

        self.__salt=salt


    def account_Create(self,name,acc_no,balance,pin):
            if len(self.acc_list)>=5:
                return "Limit Reached"
            self.name=name
            self.acc_no=acc_no
            
            self.balance=balance
            
            self.__pin=pin
            if(self.validation()):
                
                self.hash()
                BankAccount.acc_list.append(self)
            else:
                return "Inavalid Details"
           
            return "Success"   
            
             
    def todic(self):
            return {
                "name":self.name,
                "acc_no":self.acc_no,
                "balance":self.balance,
                "Hash_PIN":self.__pin_hash,
                "Salt":self.__salt
            } 

    def checkPin(self,user_pin):
        if len(user_pin) != 4 or not user_pin.isdigit():
                return False
                
        pin_encode=user_pin.encode("utf-8") 
        pin_check=hashlib.pbkdf2_hmac(
                'sha256',
                pin_encode,
                bytes.fromhex(self.__salt),
                600000
                )
        return (hmac.compare_digest(pin_check,bytes.fromhex(self.__pin_hash)))
                
            
                
           

    
    def saveTrans(self):
        with open("trans.json","w") as f:
            json.dump(self.trans,f,indent=4)

    def TransRec(self):
        with open("transRec.json","w") as f:
            json.dump(self.trans_rec,f,indent=4)
    
    def withdraw(self,draw):
       
            self.balance-=draw
            
            trans_id=str(uuid.uuid4())

            dicto={"Transaction_id":trans_id,"account_no":self.acc_no,"type":"withdraw","amount":draw,"status":"succesfull","time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),"acc_status":"active"}
            self.loadTrans()
            self.loadRec()
            self.trans.append(dicto)
            self.saveTrans()
            
            dic_rec={"Transaction_id":trans_id,"Account_Holder":self.name,"Account_NO":"X" * 6 + self.acc_no[-4:],"Type":"Withdraw","Amount":draw,"status":"succesfull","time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),}
           
            self.trans_rec.append(dic_rec)
            self.TransRec()
            
            
            return "Success"
    
    def deposite(self,depo):
        
        
            self.balance+=depo
            
            trans_id=str(uuid.uuid4())

            dicto={"Transaction_id":trans_id,"account_no":self.acc_no,"type":"deposit","amount":depo,"status":"succesfull","time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),"acc_status":"active"}
            self.loadTrans()
            self.loadRec()
            self.trans.append(dicto)
            self.saveTrans()
            
            dic_rec={"Transaction_id":trans_id,"Account_Holder":self.name,"Account_NO":"X" * 6 + self.acc_no[-4:],"Type":"Deposit","Amount":depo,"status":"succesfull","time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),}
            self.trans_rec.append(dic_rec)
            self.TransRec()
            
            return "Success"
            

    
    def transfer(self):
        if len(self.acc_list)<2:
            choi=int(input("You have only one account? wanna add more? press 1 for yes \n"))
            if choi ==1:
                self.account_Create()
        
        else:
            
            sender = self
            for i, acc in enumerate(self.acc_list, start=1):
                if acc is not sender:
                    print(f"{i}. {acc.name}")

        

            
                
            rec=int(input("To: "))
            
            if self.check(rec):
                    amt=float(input("Enter ₹: "))
                    if(amt>self.balance):
                        print("Insuffecient balance")
                    else:
                        
                        receiver=self.acc_list[rec-1]
                       
                        if(sender.checkPin() and receiver is not sender):
                            sender.balance-=amt
                            receiver.balance+=amt
                            print("Transaction succesfull")
                            print(f"Balance in (sender) account named {sender.name} = ₹{sender.balance}")
                            print(f"Balance in (reciever) account named {receiver.name} = ₹{receiver.balance}")


                            trans_id_1=str(uuid.uuid4())


                            dicton={"Transaction_id":trans_id_1,"account_no":sender.acc_no,"type":"withdraw","amount":amt,"status":"succesfull","time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),"acc_status":"active", }
                            self.trans.append(dicton)

                            trans_id_2=str(uuid.uuid4())

                            dictop={"Transaction_id":trans_id_2,"account_no":receiver.acc_no,"type":"deposit","amount":amt,"status":"succesfull","time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),"acc_status":"active"}
                            self.trans.append(dictop)
                            

                            self.saveTrans()
                            
                            dic_rec_dep={"Transaction_id":trans_id_1,"Account_Holder":receiver.name,"Account_NO":"X" * 6 + receiver.acc_no[-4:],"Type":"Deposit","Amount":amt,"status":"succesfull","time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),}
                            self.trans_rec.append(dic_rec_dep)

                            
                            dic_rec_dra={"Transaction_id":trans_id_2,"Account_Holder":sender.name,"Account_NO":"X" * 6 + sender.acc_no[-4:],"Type":"Withdraw","Amount":amt,"status":"succesfull","time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),}
                            self.trans_rec.append(dic_rec_dra)
                                               

                            self.TransRec()




                        else:
                            print("Transaction Failed")    

   



ob=BankAccount()


