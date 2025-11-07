


class account():
    
    def __init__(self,balance,acc_no):
        self.bal = balance
        self.accno = acc_no



    
    def debit(self,amount):
        self.debitedamount = amount
        
        if self.debitedamount<self.bal:
            self.bal -= amount
            print(f"the amount debited is {self.debitedamount} and thus the amount left is {self.bal}")
        else:
            print("insufficient funds")

    def credit(self,amount):
        self.creditedamount = amount
        self.bal += amount
        if self.creditedamount>0:
            print(f"the amount credited is {self.creditedamount} and thus the new amount is {self.bal}")
        else:
            print("sorry, you cant credit negative amount")
    

    def check_balance(self):
        print(f"the current balance for {self.accno} is {self.bal}")
    


    
acc1 = account(10000,123456789)
acc1.credit(555)
acc1.debit(459)
acc1.debit(4590)
acc1.check_balance()



acc2 = account(60000,8480424)
acc2.credit(55599)
acc2.debit(11000)
acc2.debit(104598)
acc2.check_balance()

# amount left is 1 ruppe only, verified by code











































