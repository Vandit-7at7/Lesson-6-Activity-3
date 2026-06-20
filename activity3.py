# 1) Store the given values:

# `mean1` (wrong mean), `wrong_number`, `correct_number`, and `total_number`.
mean1=38
wrong_num=36
correct_num=56
total_num=40
# 2) Calculate the total sum using the wrong mean:

# - Multiply `mean1` by `total_number`

# - Store it in `sum`
sum= mean1 * total_num
# - Print the sum.
print(f"The sum of 40 number is: {sum}")
# 3) Fix the sum to get the correct total:

# - Remove the wrong number (subtract `wrong_number`)

# - Add the correct number (add `correct_number`)

# - Store the corrected total in `num2`
num2= sum - ((wrong_num) - (correct_num))
# - Print the corrected sum.
print(f"The correct sum is : {num2}")
# 4) Find the correct mean:

# - Divide `num2` by `total_number`

# - Store it in `mean2`
mean2= num2 / total_num
# - Print `mean2`.
print(f"The correct mean is: {mean2}")