import csv


def ddt_tool(csv_file):
    reader = open(csv_file)
    data = csv.reader(reader)
    return list(data)[1:]
