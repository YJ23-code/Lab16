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
        print(index, column_header)

    for row in reader:
        try:
            current_date = datetime.strptime(row[0], '%Y-%m-%d')
            rate = float(row[1])
        except (ValueError, IndexError):
            continue
        else:
            dates.append(current_date)
            rates.append(rate)