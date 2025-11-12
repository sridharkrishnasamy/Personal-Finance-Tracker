import pandas as pd #to handle dataframes such cloumn and rows
import csv #to handle csv files
from datetime import datetime  #to manage date and time
from data_entry import get_date, get_amount, get_category, get_description 
import matplotlib.pyplot as plt #to plot graphs


class CSV:
    CSV_FILE = 'data.csv' #file name
    #columns in the csv file date is MM/DD/YYYY format
    COLUMNS = ['Date', 'Amount', 'Category', 'Description']
    FORMAT = '%d/%m/%Y'


    @classmethod #class method to initialize csv file
    def initailize_csv(cls):
        try:
            pd.read_csv(cls.CSV_FILE)
        except FileNotFoundError:
            df=pd.DataFrame(columns=cls.COLUMNS) #create an empty dataframe with specified columns
            df.to_csv(cls.CSV_FILE, index=False)  #to save the dataframe to csv file

    @classmethod #class method to add data entry
    def add_entry(cls,date , amount, category, description):
        new_entry = {
            'Date': date,
            'Amount': amount,
            'Category': category,
            'Description': description
        }

        with open(cls.CSV_FILE,'a',newline='') as csvfile: #open the csv file in append mode
            writer = csv.DictWriter(csvfile, fieldnames=cls.COLUMNS) #create a csv writer object
            writer.writerow(new_entry) #write the new entry to the csv file
        print("Data entry added successfully.")



    @classmethod
    def get_transactions(cls, start_date, end_date):
        df = pd.read_csv(cls.CSV_FILE)
        df["Date"] = pd.to_datetime(df["Date"], format=cls.FORMAT)
        start_date = datetime.strptime(start_date, cls.FORMAT)
        end_date = datetime.strptime(end_date, cls.FORMAT)

        mask = (df["Date"] >= start_date) & (df["Date"] <= end_date)  # Changed "date" to "Date"
        filtered_df = df.loc[mask]
        if filtered_df.empty:
            print("No transactions found in the given date range.")
        else:
            print(
                f"Transactions from {start_date.strftime(cls.FORMAT)} to {end_date.strftime(cls.FORMAT)}:"
            )
            print(filtered_df.to_string(
                index=False,
                formatters={"Date": lambda x: x.strftime(cls.FORMAT)}  # Changed "date" to "Date"
            ))

            # Fixed case sensitivity in column names
            total_income = filtered_df[filtered_df["Category"] == "Income"]["Amount"].sum()
            total_expenses = filtered_df[filtered_df["Category"] == "Expenses"]["Amount"].sum()
            balance = total_income - total_expenses
            print("\nSummary:")
            print(f"\nTotal Income: ₹{total_income:.2f}")
            print(f"Total Expenses: ₹{total_expenses:.2f}")
            print(f"Balance: ₹{balance:.2f}")
        return filtered_df


def add():
    print("Add a new data entry:")
    date = get_date(
        "Enter date (DD/MM/YYYY) or press Enter for today's date: ", allow_default=True
    )
    amount = get_amount()
    category = get_category()
    description = get_description()

    CSV.add_entry(date, amount, category, description)

def plot_graph(df):
    df.set_index('Date', inplace=True)
    income_df = df[df['Category']=='Income'].resample('D').sum().reindex(df.index, fill_value=0)
    expenses_df = df[df['Category']=='Expenses'].resample('D').sum().reindex(df.index, fill_value=0)
    
    plt.figure(figsize=(10,5))
    plt.plot(income_df.index, income_df['Amount'], label='Income', color='green')
    plt.plot(expenses_df.index, expenses_df['Amount'], label='Expenses', color='red')
    plt.xlabel('Date')
    plt.ylabel('Amount (₹)')
    plt.title('Income and Expenses Over Time')  
    plt.legend()
    plt.grid(True)
    plt.show()

def main():
    while True:
        print("1.Add a new transaction")
        print("2.View transactions summary")
        print("3.Exit")
        choice = input("Enter your choice (1-3): ").strip() 
        if choice == '1':
            add()
        elif choice == '2':
            start_date = get_date("Enter start date (DD/MM/YYYY): ")
            end_date = get_date("Enter end date (DD/MM/YYYY): ")
            df=CSV.get_transactions(start_date, end_date)
            if input('Do you want to plot the graph? (y/n): ').strip().lower()=='y':
                plot_graph(df)
        elif choice == '3':
            print("Exiting... ")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 3.")

if __name__ == "__main__":
    CSV.initailize_csv() #initialize the csv file
    main()  #call the main function

