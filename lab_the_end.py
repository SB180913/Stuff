"""
Sophia Babayev, Section 10
Recurtion 
"""

def hailstone(height):
	if height < 0:
		print("Invalid height. Please enter a positive integer.")
		return
	if height == 1:
		print("Height of " + str(height))
	elif height % 2 == 0:
		print("Height of " + str(height))
		hailstone(height // 2)
	else:
		print("Height of " + str(height))
		hailstone(3 * height + 1)


if __name__ == "__main__":
	print("Welcome to Hailstone Simulator!")
	height = int(input("Please enter a height for the hailstone to start at: "))
	hailstone(height) 	
	print("Thank you for using the Hailstone Simulator!")
