class Bank():
    branch = "Marathalli"
    ISFC = 'SBI02345672'
    ROI = 0.7

    def __init__(self,name,mobno,aadhar,gender,bal,pin):
        self.name = name
        self.mobno = mobno
        self.aadhar = aadhar
        self.gender = gender
        self.bal = bal
        self.pin = pin

    def Details(self):
        print(f'name         ={self.name}')
        print(f'moblie       ={self.mobno}')
        print(f'aadhar no    ={self.aadhar}')
        print(f'gender       ={self.gender}')

    @classmethod
    def updatebranch(cls):
        cls.branch = 'Hebbal'

    def withdraw(self):
        count = 3
        while count!=0:
            print(f'Number of Attempts is {count}')
            if self.password() == self.pin:
                amount = int(input("Enter the amount to withdraw:"))
                if self.bal >=amount:
                    if 100<=amount<=10000:
                        if amount%100 ==0:
                            self.bal-=amount
                            print('Debited successfully')
                            print(f'Available bal : {self.bal}')
                            break
                        else:
                            print('Incorrect Denominators')
                    else:
                        print('Enter a valid amount')
                else:
                    print('Insufficient Balance')
                    break
            else:
                print('Invalid pin')
                count-=1
        else:
            print('Try after 24 hours')

    def deposite(self):
        cash = int(input('enter the amount to deposit'))
        if 100<=cash<=10000:
            if cash%100==0:
                self.bal+=cash
                print("Amount credited successfully")
                print(f'updated balance is {self.bal}')
            else:
                print('incorrect denominators')
        else:
            print('enter a valid amount')

    def checkbalance(self):
        count =3
        while count!=0:
            print(f'Number of Attempts is {count}')
            if self.password() == self.pin:
                print(f'Available balance : {self.bal}')
                break
            else:
                print('Invalid pin')
                count-=1
        else:
            print('Try after 24 hours')
    @staticmethod
    def password():
        a = int(input('Enter 4-digit pin: '))
        return a
    def changepin(self):
        if self.password()==self.pin:
            self.pin = int(input('enter new 4-digit pin'))


user1 = Bank('Rahul',6345678923,234567898723,'male',20000,7689)
user2 = Bank('Ramya',7760594241,678976543256,'Female',30000,4567)

user1.withdraw()

   
           
               

                                
        
    
