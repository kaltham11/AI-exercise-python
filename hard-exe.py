import pandas as pd

class Expense:
    def __init__(self,category, amount, date):
        self.category=category
        self.amount=amount
        self.date=date

    def __str__(self):
        return f"The category is {self.category} - {self.amount} OMR on {self.date}"

class ExpenseManager:

    def __init__(self):
        self.expenses=[]

    def add_expense(self):
           category=input("Enter the category: ")
           amount=float(input("Enter the amount: "))
           date=input("Enter the date(YYYY-MM-DD): ")
           new_Expense=Expense(category,amount,date)
           self.expenses.append(new_Expense)
    def view_expenses(self):
         for exp in self.expenses:
              print(exp)
    
    def category_summary(self):
       category_summary={}
       for exp in self.expenses:
        category_summary[exp.category]= category_summary.get(exp.category,0) + exp.amount
       print(category_summary)

    def save_to_csv(self):
          rows=[]
          for exp in self.expenses:
              rows.append({
                  "category": exp.category,
                  "amount": exp.amount,
                   "date": exp.date 
              })
          expenses_df=pd.DataFrame(rows)
          expenses_df.to_csv("expenses.csv", index=False)

    def load_from_csv(self):
        expenses_df=pd.read_csv("expenses.csv")
        self.expenses=[]
        for _, row in expenses_df.iterrows():
            expense=Expense(
                category=row["category"],
                amount=row["amount"],
                date=row["date"]
            ) 
            self.expenses.append(expense)
        print("Loaded successfully!")

manager=ExpenseManager()
while(True):
    print("===== Expense Tracker =====")
    print("1. Add a new expense")
    print("2. View all expenses")
    print("3. View total spent per category")
    print("4. Save to CSV")
    print("5. Load from CSV")
    print("6. Exit")

    choice = input("Enter your choice: ")
   

    if(choice=="1"):
      manager.add_expense()
    elif(choice=="2"):
        manager.view_expenses()
    elif(choice=="3"):
        manager.category_summary()
    elif(choice=="4"):
        manager.save_to_csv()
    elif(choice=="5"):
        manager.load_from_csv()
    elif(choice=="6"):
        print("GoodBye")
        break
    else:
        print("Invalid option. Please try again")



    
       

