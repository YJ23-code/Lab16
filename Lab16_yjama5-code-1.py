"""
Program: Ohio unemployment data 
Author: Yash Jama
Purpose: Read Ohio unemployment data from a CSV file and create a graph.
Date: 12/6/2026
"""
import matplotlib.pyplot as plt
import csv
from datetime import datetime

filename = 'OHUR.csv'

dates = []
rates = []

with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    for index, column_header in enumerate(header_row):
        if column_header == 'DATE':
            date_index = index
        elif column_header == 'OHUR':
            rate_index = index

    for row in reader:
        try:
            current_date = datetime.strptime(row[date_index], '%Y-%m-%d')
            rate = float(row[rate_index])
        except (ValueError, IndexError):
            continue
        else:
            dates.append(current_date)
            rates.append(rate)

plt.style.use('seaborn-v0_8-darkgrid')

fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(dates, rates, color='blue')
ax.set_title('Ohio Unemployment (by Month): 1976 - 2022')
ax.set_xlabel('Date')
ax.set_ylabel('Unemp Rate')

fig.autofmt_xdate()

plt.savefig('ohio_unemployment.png')
plt.show()