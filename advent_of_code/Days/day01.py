from utils.datahandler import read_data

def handle(data):
	data = [[int(num) for num in line.split("   ")] for line in data.split("\n")]
	data = [[line[0] for line in data], [line[1] for line in data]]
	return data

def day01(data):
	data_day01 = [sorted(data[0]), sorted(data[1])]
	return sum([abs(data_day01[1][i] - data_day01[0][i]) for i in range(len(data[0]))])

def day02(data):
	return sum([data[0][i] * data[1].count(data[0][i]) for i in range(len(data[0]))])

data = read_data(__file__)
data = handle(data)
print(day01(data))
print(day02(data))