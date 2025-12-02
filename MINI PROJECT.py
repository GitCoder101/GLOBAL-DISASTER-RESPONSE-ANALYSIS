import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("C:\\Users\\Admin\\Downloads\\english\\DATASET.csv")
# Ensure year column from the date
df['date'] = pd.to_datetime(df['date'])

# Extract year into a new column
df['year'] = df['date'].dt.year

# Filter for Brazil and India only
countries = ['Brazil', 'India']
df_filtered = df[df['country'].isin(countries)]



# 1. Average casualties by disaster type (bar plot)
avg_casualties = df_filtered.groupby(['disaster_type', 'country'])['casualties'].mean().unstack()
avg_casualties.plot(kind='bar', figsize=(14,6))
plt.title('Average Casualties by Disaster Type for Brazil and India')
plt.xlabel('Disaster Type')
plt.ylabel('Average Casualties')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 2. Total economic loss by disaster type (bar plot)
total_loss = df_filtered.groupby(['disaster_type', 'country'])['economic_loss_usd'].sum().unstack()
total_loss.plot(kind='bar', figsize=(14,6))
plt.title('Total Economic Loss (USD) by Disaster Type for Brazil and India')
plt.xlabel('Disaster Type')
plt.ylabel('Total Economic Loss (USD)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 3. Preparedness score over time (line plot)
prep_score = df_filtered.groupby(['year', 'country'])['response_efficiency_score'].mean().unstack()
prep_score.plot(kind='line', marker='o', figsize=(12,6))
plt.title('Average Preparedness Score Over Time for Brazil and India')
plt.xlabel('Year')
plt.ylabel('Preparedness Score')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 4. Severity vs economic loss (scatter plot)
plt.figure(figsize=(12,6))
for country in countries:
    subset = df_filtered[df_filtered['country'] == country]
    plt.scatter(subset['severity_index'], subset['economic_loss_usd'], label=country, alpha=0.6)
plt.title('Severity Index vs Economic Loss for Brazil and India')
plt.xlabel('Severity Index')
plt.ylabel('Economic Loss (USD)')
plt.legend()
plt.tight_layout()
plt.show()

# 5. Disasters by type and year (stacked bar chart)
disaster_year_count = df_filtered.groupby(['year', 'disaster_type']).size().unstack(fill_value=0)
disaster_year_count.plot(kind='bar', stacked=True, figsize=(14,8))
plt.title('Disasters by Type and Year (Combined Brazil & India)')
plt.xlabel('Year')
plt.ylabel('Number of Disasters')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 6. Preparedness vs recovery (scatter plot by disaster type and colored by country)
plt.figure(figsize=(14,6))
markers = {'Brazil':'o', 'India':'s'}
colors = plt.cm.tab10.colors

for i, disaster_type in enumerate(df_filtered['disaster_type'].unique()):
    subset = df_filtered[df_filtered['disaster_type'] == disaster_type]
    for country in countries:
        subset_c = subset[subset['country'] == country]
        plt.scatter(subset_c['response_efficiency_score'], subset_c['recovery_days'],
                    label=f"{disaster_type} - {country}",
                    marker=markers[country], alpha=0.7)
plt.title('Preparedness (Response Efficiency) vs Recovery Days by Disaster Type')
plt.xlabel('Response Efficiency Score')
plt.ylabel('Recovery Days')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()
