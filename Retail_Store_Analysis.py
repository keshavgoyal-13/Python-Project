import pandas as pd

df=pd.read_csv("C:\\Users\\Keshav Goyal\\OneDrive\\Desktop\\Python Program\\Local_Retail_Store_Dataset_550_Rows.csv")

print(df.head())
lowest_footfall_day=df['Transaction_ID'].groupby(df['Day']).count().idxmin()
highest_footfall_day=df['Transaction_ID'].groupby(df['Day']).count().idxmax()

time_block=pd.to_datetime(df['Time'], format='%H:%M').dt.hour
df['time_block']=pd.cut(time_block, bins=[9,13,17,20], labels=['Morning', 'Afternoon', 'Evening'])
peak_hours=df.groupby('time_block')['Transaction_ID'].count().idxmax()
lowest_hours=df.groupby('time_block')['Transaction_ID'].count().idxmin()

print("Lowest Footfall on: ", lowest_footfall_day)
print("Highest Footfall on: ", highest_footfall_day)
print("Average Footfall on Weekdays: ", df['Transaction_ID'].groupby(df['Day']).count().mean().round(2))
print("Count of Transaction per Day: \n", df['Transaction_ID'].groupby(df['Day']).count().sort_values())
print("Peak Hours of Footfall: ", peak_hours)
print("Lowest Hours of Footfall: ", lowest_hours)

suggestions_dict = {
    "Peak_Hours": f"Run flash sales, keep all billing counters open, and increase floor staff during {peak_hours} hours.",
    "Lowest_Hours": f"Offer Happy Hour discounts or loyalty point multipliers during {lowest_hours} hours to boost traffic.",
    "Highest_Day": f"Schedule major product launches and restock heavily prior to {highest_footfall_day}.",
    "Lowest_Day": f"Run specific weekday promos (e.g., 'Bundle Deals') on {lowest_footfall_day} to clear slow-moving inventory."
}

def print_suggestions():
    while True:
        print("\n" + "="*40)
        print("          RETAIL STORE SUGGESTIONS          ")
        print("="*40)
        print("1. Suggestions for a Specific Day")
        print("2. Suggestions for All Days (Full Summary)")
        print("3. Exit")
        print("="*40)
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            day = input("Enter the day (e.g., Monday, Tuesday): ").strip().capitalize()
            # Verify if the day exists in the dataset to avoid typos
            if day in df['Day'].unique():
                print(f"\n--- Suggestions for {day} ---")
                if day == highest_footfall_day:
                    print(f"- Peak Day Strategy: {suggestions_dict['Highest_Day']}")
                elif day == lowest_footfall_day:
                    print(f"- Low Day Strategy: {suggestions_dict['Lowest_Day']}")
                else:
                    print("- Steady Day Strategy: Maintain standard operations. Cross-promote items from peak hours.")
                
                print(f"- General Time Strategy: Maximize staff during {peak_hours} and run promos during {lowest_hours}.")
            else:
                print("Invalid day entered. Please check your spelling and try again.")
                
        elif choice == '2':
            print("\n--- Complete Actionable Suggestions ---")
            print(f"1. Peak Traffic ({highest_footfall_day}): {suggestions_dict['Highest_Day']}")
            print(f"2. Low Traffic ({lowest_footfall_day}): {suggestions_dict['Lowest_Day']}")
            print(f"3. Daily Peak ({peak_hours}): {suggestions_dict['Peak_Hours']}")
            print(f"4. Daily Low ({lowest_hours}): {suggestions_dict['Lowest_Hours']}")
            
        elif choice == '3':
            print("Exiting the suggestions menu. Have a great day!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 3.")

# Call the function to run the interactive menu
print_suggestions()