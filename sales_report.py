
import pandas as pd 


df = pd.read_csv("sales.csv", skipinitialspace=True) #reading to see my created csv file 
#skipinitialspace=True for skiping any leading spaces or trailing spaces
df["Region"] = df["Region"].str.strip() # Strip whitespace from all text/object columns
df["Product"] = df["Product"].str.strip()

print(df) #printing the new created csv

df["Total"] = df["Quality"] * df["Price"] # adding a new column called total and calculating the total value 
print(df) #printing the csv with the newly created column total 


print("The grand total of sales is:", df["Total"].sum()) #function sum for total sales
print("The maximum price of items sold is:", df["Price"].max()) #function max for the maximum number of sales
print("The minimum price of items sold is:", df["Price"].min()) #function min for the minimum number of sales 
print(f"The average price of items sold is: {df["Price"].mean():.2f}") #average total sales using function mean to 2 decimals

Product_sales =df.groupby("Product")["Total"].sum() #grouping by products
print(Product_sales)

Region_sales =df.groupby("Region")["Total"].sum() #grouping by regions
print(Region_sales)

Top_product = Product_sales.sort_values(ascending = False) #getting the best selling product 
print(Top_product)

def sales_summary(): #function for the summary of sales: sum, max, min, average
    print("==============================")
    print("       SALES REPORT")
    print("==============================")
    print(f"Grand Total Sales: Ksh {df['Total'].sum():,}")
    print(f"Highest Sale:      Ksh {df['Price'].max():,}")
    print(f"Lowest Sale:       Ksh {df['Price'].min():,}")
    print(f"Average Sale:      Ksh {df['Price'].mean():,.2f}")
    print("==============================")

sales_summary()


def product_region_summary(): #function for summary of product sales and region sales
    print("==============================")
    print("     SALES BY PRODUCT")
    print("==============================")
    product_sales = df.groupby("Product")["Total"].sum().sort_values(ascending=False)
    for product, total in product_sales.items():
        print(f"{product}: Ksh {total:,}")

    print("==============================")
    print("     SALES BY REGION")
    print("==============================")
    region_sales = df.groupby("Region")["Total"].sum().sort_values(ascending=False)
    for region, total in region_sales.items():
        print(f"{region}: Ksh {total:,}")
    print("==============================")

product_region_summary()


def save_report(): #saving the report 
    with open("sales_report.txt", "w") as f:
        f.write("==============================
")
        f.write("       SALES REPORT
")
        f.write("==============================
")
        f.write(f"Grand Total Sales: Ksh {df['Total'].sum():,}
")
        f.write(f"Highest Sale:      Ksh {df['Price'].max():,}
")
        f.write(f"Lowest Sale:       Ksh {df['Price'].min():,}
")
        f.write(f"Average Sale:      Ksh {df['Price'].mean():,.2f}
")
        f.write("==============================
")
        f.write("     SALES BY PRODUCT
")
        f.write("==============================
")
        product_sales = df.groupby("Product")["Total"].sum().sort_values(ascending=False)
        for product, total in product_sales.items():
            f.write(f"{product}: Ksh {total:,}
")
        f.write("==============================
")
        f.write("     SALES BY REGION
")
        f.write("==============================
")
        region_sales = df.groupby("Region")["Total"].sum().sort_values(ascending=False)
        for region, total in region_sales.items():
            f.write(f"{region}: Ksh {total:,}
")
        f.write("==============================
")
    print("Report saved to sales_report.txt!")

save_report()


def menu(): #menu for selecting the choice 
    while True:
        print("
================================")
        print("  SALES REPORT MENU")
        print("1. View Sales Summary")
        print("2. View Product & Region Breakdown")
        print("3. Save Report to File")
        print("4. Exit")
        print("
================================")
        print("
================================")
        try:
            choice = int(input("Enter your choice"))
            if choice ==1:
                sales_summary()

            elif choice ==2:
                product_region_summary()
            elif choice ==3:
                save_report()
            elif choice ==4:
                print("Goodbye")
                break
            else:
                print("Invalid choice please try again")
        except ValueError:
                print("Enter numbers only")


menu()
