import array as arr
array_num = arr.array('i', [1,2,3,5,3,4,7,9,4,3])
print("Orginal array: " + str(array_num))
print("Number of occurrences of tthe nmber 3 in the given array: " + str(array_num.count(3)))
array_num.reverse()
print("Reverse orde of the items: " +str(array_num))