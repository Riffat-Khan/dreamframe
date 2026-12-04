# Online Python compiler (interpreter)
# Write and run Python online using this editor.
def check_palindrome(palindrome):
  if palindrome == palindrome[::-1]:
    return True
  else:
    return False

def factorial(number):
  if number == 0:
    return 1
  else: 
    return number*factorial(number-1)


def find_factorial(number):
  fact = 1
  for num in range(number):
    if num == 0:
      continue
    else: 
      fact = fact*(num+1)
  return fact


def find_largest(nums):
  largest = sorted(nums)[-1]
  rev = sorted(nums)[::-1]
  for num in range(len(nums)):
    if rev[num] < largest:
      sec_lrg = rev[num]
      break
  return largest, sec_lrg
  

def the_largest(nums):
  lrg = sec = 0
  for num in nums:
    if num > lrg:
      sec = lrg
      lrg = num
  return lrg, sec


def count_freq(frequency):
  freq_count = {}
  for freq in frequency:
    if freq in freq_count:
      freq_count[freq]+=1
    else:
      freq_count[freq] = 1

  return freq_count
    

def check_prime(number):
  is_prime = True
  for num in range(number//2):
    if num != 0 and number%2 != 0 and number%num != 0:
      is_prime = True
    else:
      is_prime =  False

  return is_prime


def check_common(one, two):
  common = []
  for each in one:
    if each in two and each not in common:
      common.append(each)

  return common


# def remove_dupe(dupes):
#   for i in range(len(dupes)):
#     for j in range(i+1,(len(dupes))):
#       if dupes[i]== dupes[j]:
#         for k in range(j,len(dupes)-1):
#           dupes[k] = dupes[k+1]

#         dupes.pop()
#   return dupes


def remove_dupe(dupes):
  i=0
  while i < len(dupes):
    j = i+1
    while j < len(dupes):
      if dupes[i] == dupes[j]:
        k = j
        while k < (len(dupes)-1):
          dupes[k] = dupes[k+1]
          k+=1
        dupes.pop()
      else:
        j+=1
    i+=1
  return dupes


def set_rem_dupes(dupes):
  unique = list(set(dupes))
  return unique

def extra_rem_dupes(dupes):
  unique = []
  for dupe in dupes:
    if dupe not in unique:
      unique.append(dupe)
  return unique



def longest_sub_str(strr):
  longest = []
  for each in strr:
    if each in longest:
      break
    else:
      longest.append(each)

  return ''.join(longest)


def comb_sum(given_lst, sum):
  combination = []
  for i in range(len(given_lst)):
    for j in range(i+1, (len(given_lst))):
      if int(given_lst[i] + given_lst[j]) == sum:
        combination.append([ given_lst[i],  given_lst[j]])

  return combination


def max_prod(integer_lst):
  prodcut_combo = []
  max_product = 0
  for i in range(len(integer_lst)):
    for j in range(i+1, (len(integer_lst))):
      if (integer_lst[i]*integer_lst[j]) > max_product:
        prodcut_combo = [integer_lst[i], integer_lst[j]]
        max_product = (integer_lst[i]*integer_lst[j])

  return prodcut_combo


def bubble_sort(messy_lst):
  for i in range(len(messy_lst)):
    for j in range(0, (len(messy_lst)-1)):
      if messy_lst[j] > messy_lst[j+1]:
        messy_lst[j], messy_lst[j+1] = messy_lst[j+1], messy_lst[j]

  return messy_lst


def selection_sort(selection_lst):
  for i in range(len(selection_lst)):
    min_index = i
    for j in range(i+1, (len(selection_lst))):
      if selection_lst[j] < selection_lst[min_index]:
        selection_lst[min_index], selection_lst[j] = selection_lst[j], selection_lst[min_index]

  return selection_lst


def insertion_sort(insertion_lst):
  for i in range(1, len(insertion_lst)):
    curr = insertion_lst[i]
    prev = i-1
    while(prev>=0 and insertion_lst[prev]>curr):
      insertion_lst[prev+1] = insertion_lst[prev]
      prev-=1

    insertion_lst[prev+1] = curr

  return insertion_lst
      

def merge_sort(left,right):
  result = []
  i = 0
  j = 0
  while i<len(left) and j<len(right):
    if left[i] < right[j]:
      result.append(left[i])
      i+=1
    else:
      result.append(right[j])
      j+=1

  result.extend(left[i:])
  result.extend(right[j:])

  return result


def merge_mid(merge_lst):
  if len(merge_lst) <=1:
    return merge_lst

  mid = len(merge_lst) // 2

  left = merge_mid(merge_lst[:mid])
  right = merge_mid(merge_lst[mid:])

  return merge_sort(left, right)



def quick_sort(quick_lst):
  if len(quick_lst)<=1:
    return quick_lst

  pivot = quick_lst[-1]
  left = []
  right = []

  for i in quick_lst[:-1]:
    if i > pivot:
      right.append(i)
    else:
      left.append(i)

  return quick_sort(left) + [pivot] + quick_sort(right)


def binary_search(binary_lst, target):
  left = 0
  right = len(binary_lst) - 1

  while(left <= right):
    mid = (left + right) // 2
    if binary_lst[mid] == target:
      return f"Found {binary_lst[mid]} at index {mid}"
      
    elif target >= binary_lst[mid]:
      left = mid+1
    else:
      right = mid-1
  return -1
    

def rec_binary_search(lst, target):
  left = 0
  right = len(lst) - 1
  def binary_recurr(left, right):
    if left > right:
      return -1
    mid = (left + right) //2
    if target > lst[mid]:
      return binary_recurr(mid+1, right)
    elif target < lst[mid]:
      return binary_recurr(left, mid-1)
    else:
      return f"Found {lst[mid]} at index {mid}"

  return binary_recurr(left, right)
      





    

if __name__ == "__main__":
  yes = check_palindrome('abchcba')
  no = check_palindrome('abcbh')
  print("Write a Python program to check if a string is a palindrome")
  print(yes, no)

  print("Write a Python program to find the factorial of a number.")
  fact = find_factorial(5)
  fact_rev = factorial(5)                 
  print(fact, fact_rev)

  print("Write a Python program to find the largest and second largest element in a list.")
  largest, sec_lrg = find_largest([2,6,2,5,8,2,1,8,5,2,19,19])
  lrg, sec = the_largest([2,6,2,5,8,2,1,8,5,2,19,19])
  print(lrg, sec)
  print(largest, sec_lrg)

  print("")
  frequency_count = count_freq([2,6,2,5,8,2,1,8,5,2,19,19])
  print(frequency_count)


  print("Write a Python program to check if a number is prime.")
  if_prime = check_prime(18)
  print(if_prime)


  print("Write a Python program to find the common elements between two lists.")
  have_common = check_common([2,4,2,5,7,8,2], [5,3])
  print(have_common)


  print("")
  unique = remove_dupe([2,6,2,5,8,2,1,8,5,2,19,19])
  print(unique)
  unique = set_rem_dupes([2,6,2,5,8,2,1,8,5,2,19,19])
  print(unique)
  unique = extra_rem_dupes([2,6,2,5,8,2,1,8,5,2,19,19])
  print(unique)


  print("")
  longest_sub_string = longest_sub_str("bcsdhcbjkcnxdjqdd")
  print(longest_sub_string)


  print("")
  sum_combo = comb_sum([2,6,2,5,8,2,1,8,5,2,19,19,3], 9)
  print(sum_combo)


  print("")
  max_product = max_prod([2,6,2,5,8,2,1,8,5,2,19,3])
  print(max_product)


  print("BUBBLE SORTING")
  bubble_sorted_list = bubble_sort([2,6,2,5,8,2,1,8,5,2,19,15, 3])
  print(bubble_sorted_list)


  print("SELECTION SORTING")
  selection_sort_list = selection_sort([2,6,2,5,8,2,1,8,5,2,19,15, 3])
  print(selection_sort_list)


  print("INSERTION SORTING")
  insertion_sort_list = insertion_sort([2,6,2,5,8,2,1,8,5,2,19,15,3])
  print(insertion_sort_list)

  
  print("MERGE SORTING")
  merge_sort_list = merge_mid([2,6,2,5,8,2,1,8,5,2,19,15,3])
  print(merge_sort_list)


  print("QUICK SORTING")
  quick_sort_list = quick_sort([2,6,2,5,8,2,1,8,5,2,19,15,3])
  print(quick_sort_list)

  print("SEARCH ALGO!!!!!!!!!!!!!!!!!!!!!")
  print("BINARY SEARCH")
  binary_lst = binary_search([1, 2, 2, 2, 2, 3, 5, 5, 6, 8, 8, 15, 19], 6)
  print(binary_lst)
  binary_lst_no = binary_search([1, 2, 2, 2, 2, 3, 5, 5, 6, 8, 8, 15, 19], 45)
  print(binary_lst_no)

  rec_binary_search
  print("BINARY SEARCH")
  binary_lst = rec_binary_search([1, 2, 2, 2, 2, 3, 5, 5, 6, 8, 8, 15, 19], 6)
  print(binary_lst)
  binary_lst_no = rec_binary_search([1, 2, 2, 2, 2, 3, 5, 5, 6, 8, 8, 15, 19], 45)
  print(binary_lst_no)



