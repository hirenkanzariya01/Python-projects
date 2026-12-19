import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class Bookstore:
    def __init__(self):
        self.inventory_file = "inventory.csv"
        self.sales_file = "sales.csv"
        self.inventory_df = pd.DataFrame()
        self.sales_df = pd.DataFrame()
        self.load_data()

    def load_data(self):
        if os.path.exists(self.inventory_file):
            self.inventory_df = pd.read_csv(self.inventory_file)
            self.inventory_df.dropna(inplace=True)
            self.inventory_df["Price"] = pd.to_numeric(
                self.inventory_df["Price"], errors="coerce"
            )
            self.inventory_df["Quantity"] = pd.to_numeric(
                self.inventory_df["Quantity"], errors="coerce"
            )
            self.inventory_df.dropna(inplace=True)
            self.inventory_df["Quantity"] = self.inventory_df["Quantity"].astype(int)
        else:
            self.inventory_df = pd.DataFrame(
                columns=["Title", "Author", "Genre", "Price", "Quantity"]
            )

        if os.path.exists(self.sales_file):
            self.sales_df = pd.read_csv(self.sales_file)
            self.sales_df.dropna(inplace=True)
            self.sales_df["Date"] = pd.to_datetime(
                self.sales_df["Date"], errors="coerce"
            )
            self.sales_df["Quantity Sold"] = pd.to_numeric(
                self.sales_df["Quantity Sold"], errors="coerce"
            )
            self.sales_df["Total Revenue"] = pd.to_numeric(
                self.sales_df["Total Revenue"], errors="coerce"
            )
            self.sales_df.dropna(inplace=True)
            self.sales_df["Quantity Sold"] = self.sales_df["Quantity Sold"].astype(int)
        else:
            self.sales_df = pd.DataFrame(
                columns=["Date", "Title", "Quantity Sold", "Total Revenue"]
            )

    def save_data(self):
        self.inventory_df.to_csv(self.inventory_file, index=False)
        self.sales_df.to_csv(self.sales_file, index=False)

    def add_book(self, title, author, genre, price, quantity):
        new_book = {
            "Title": title,
            "Author": author,
            "Genre": genre,
            "Price": price,
            "Quantity": quantity,
        }

        self.inventory_df.loc[len(self.inventory_df)] = new_book

        self.save_data()
        print("book added succesfully")

    def remove_book(self, title):
        self.inventory_df = self.inventory_df[
            self.inventory_df["Title"].str.lower() != title.lower()
        ]
        self.inventory_df.reset_index(drop=True, inplace=True)
        self.save_data()
        print("book removed succesfully")

    def update_inventory(self, title, quantity):
        book = self.inventory_df["Title"].str.lower() == title.lower()
        self.inventory_df.loc[book, "Quantity"] = quantity
        self.save_data()
        print("stock updated succesfully")

    def record_sale(self, title, quantity):
        book = self.inventory_df["Title"].str.lower() == title.lower()
        if not book.any():
            print("book not found ")
            return

        stock = self.inventory_df.loc[book, "Quantity"].values[0]
        price = self.inventory_df.loc[book, "Price"].values[0]

        if quantity > stock:
            print("not enough stock available")
            return

        self.inventory_df.loc[book, "Quantity"] -= quantity
        revenue = price * quantity

        new_sale = {
            "Date": pd.Timestamp.today().normalize(),
            "Title": title,
            "Quantity Sold": quantity,
            "Total Revenue": revenue,
        }

        self.sales_df.loc[len(self.sales_df)] = new_sale
        self.save_data()
        print(f"sale recorded successfully  Total {revenue}")

    def _get_merged_sales(self):

        return pd.merge(
            self.sales_df,
            self.inventory_df[["Title", "Author", "Genre", "Price"]],
            on="Title",
            how="left",
        )

    def generate_report(self):
        if self.sales_df.empty or self.inventory_df.empty:
            print("no data available")
            return
        total_revenue = np.sum(self.sales_df["Total Revenue"])
        total_sold = np.sum(self.sales_df["Quantity Sold"])
        avg_price = np.mean(self.inventory_df["Price"])

        monthly = self.sales_df.set_index("Date").resample("ME")["Total Revenue"].sum()
        if len(monthly) > 1:
            growth = np.diff(monthly) / monthly.values[:-1] * 100
            avg_growth = np.mean(growth)
        else:
            avg_growth = 0

        best_sellers = self.sales_df.groupby("Title")["Quantity Sold"].sum()
        best_sellers = best_sellers.sort_values(ascending=False)

        merged = self._get_merged_sales()
        genre_revenue = merged.groupby("Genre")["Total Revenue"].sum()
        genre_revenue = genre_revenue.sort_values(ascending=False)

        print("\n========== BOOKSTORE REPORT ==========")
        print("Total Books       :", len(self.inventory_df))
        print("Total Sold        :", total_sold)
        print("Total Revenue     :", total_revenue)
        print("Average Price     :", avg_price)
        print("Monthly Growth    :", round(avg_growth, 2), "%")

        print("\nTop 3 Best Selling Books")
        print(best_sellers.head(3))

        print("\nRevenue by Genre")
        print(genre_revenue)

        print("=================================")

    def visualize_data(self):

        if self.sales_df.empty or self.inventory_df.empty:
            print("no data available")
            return

        merged = self._get_merged_sales()

        fig, axes = plt.subplots(2, 2, figsize=(15, 11))
        genre_sales = merged.groupby("Genre")["Quantity Sold"].sum()

        sns.barplot(x=genre_sales.index, y=genre_sales.values, ax=axes[0, 0])
        axes[0, 0].set_title("Books Sold by Genre")

        # Line chart
        monthly = self.sales_df.set_index("Date").resample("ME")["Total Revenue"].sum()
        axes[0, 1].plot(monthly.index.strftime("%Y-%m"), monthly.values, marker="o")
        axes[0, 1].set_title("Monthly Sales")

        # Pie chart
        genre_revenue = merged.groupby("Genre")["Total Revenue"].sum()
        axes[1, 0].pie(
            genre_revenue.values, labels=genre_revenue.index, autopct="%1.1f%%"
        )
        axes[1, 0].set_title("Revenue by Genre")

        # heatmap
        book_stats = merged.groupby("Title").agg(
            {"Price": "mean", "Quantity Sold": "sum", "Total Revenue": "sum"}
        )

        sns.heatmap(book_stats.corr(), annot=True, ax=axes[1, 1])
        axes[1, 1].set_title("Sales Correlation")

        plt.tight_layout()
        plt.show()


def main():
    store = Bookstore()
    while True:
        print("\n===== BOOKSTORE MENU =====")
        print("1. View Inventory")
        print("2. Add Book")
        print("3. Remove Book")
        print("4. Update Stock")
        print("5. Record Sale")
        print("6. Generate Report")
        print("7. Show Charts")
        print("8. Exit")

        choice = input("enter your choice :- ")
        if choice == "1":
            print(store.inventory_df.to_string(index=False))

        elif choice == "2":
            title = input("enter book title :- ")
            author = input("enter author name :- ")
            genre = input("enter book genre :- ")
            price = float(input("enter book price :- "))
            qty = int(input("enter book quntity :- "))

            store.add_book(title, author, genre, price, qty)

        elif choice == "3":
            title = input("enter book title to remove :- ")
            store.remove_book(title)

        elif choice == "4":
            title = input("enter book title to update :- ")
            qty = int(input("enter new stock quntity :- "))
            store.update_inventory(title, qty)

        elif choice == "5":
            title = input("enter book title sold :- ")
            qty = int(input("enter sold quntity :- "))
            store.record_sale(title, qty)

        elif choice == "6":
            store.generate_report()

        elif choice == "7":
            store.visualize_data()

        elif choice == "8":
            print("goodbyeee")
            break

        else:
            print("invalid choice")


if __name__ == "__main__":
    main()
