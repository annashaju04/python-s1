import csv
with open("employee.csv","r") as file:
 reader=csv.reader(file)
 for column in reader:
   print(column[2])
