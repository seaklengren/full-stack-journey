# # Review
# # How to slice in python
# # what is slicing? 
# #-> the procress of extracting elements from the list or string.
# # syntact list[start:end:step], end is non inclusive
# my_list = [0,1,2,3,4,5,6,7,8,9]
# # accessing a single value from the list
# print(my_list[-2])
# # acessing a range
# print(my_list[:3]) # out [0,1,2]
# print(my_list[::2]) # out [0,2,4,6,8]
#####################################
# Credit Card Validator
# 1. Remove any (-) or ' '
# 2. Add all digits in the odd places from right to left (0, 1, 2, 3, 4, 5, 6, 7, 8, 9)
# 3. Double every second digit from right to left.
#       (if result is a two-digit number,
#       and the two-digit number together to get a single digit.)
# 4. sum the total of step 2 & 3
# 5. if sum is divisible by 10, the credit card is valid

odd_number = 0
even_number = 0

credit_card = input("Enter the credit cared: ")
credit_card = credit_card.replace('-','')
credit_card = credit_card.replace(' ','')
print(credit_card)

for digit in credit_card[::-1]:
    if int(digit) % 2 != 0:
        print(digit)
        odd_number += int(digit)

print(odd_number)


















































# sum_odd_digits = 0
# sum_even_digits = 0
# total = 0
# # step 1
# card_number = input("Enter the credit card number: ")
# card_number = card_number.replace("-", "")
# card_number = card_number.replace(" ","")
# card_number = card_number[::-1] # reverse the string

# # step 2
# for x in card_number[::2]:
#     sum_even_digits += int(x)

# # step 3
# for x in card_number[1::2]:
#     x = int(x * 2)
#     if x >= 10:
#         sum_even_digits += 1 + (x % 10)
#     else:
#         sum_even_digits += x
# # step 4
# total = sum_odd_digits + sum_odd_digits

# # step 5
# if total % 10 == 0:
#     print("Valid")
# else:
#     print("Valid")




