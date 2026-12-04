

import csv


with open("C:\\Users\\Vedika\\OneDrive\\Desktop\\pythhhhhhhhhhhhhhhhhhhon.csv", newline='') as csvfile:
    data = csv.reader(csvfile, delimiter=',')
    for row in data:
        print(''.join(row))
