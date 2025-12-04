
#Part A
summed_invalid_ids = 0

# with open("input_a_day2.txt", "r") as f:
#     all_ids = f.readlines()
#     id_ranges = all_ids[0].split(",")
#     for id_range in id_ranges:
#         bounds = id_range.split("-")
#         lower_bound, upper_bound = int(bounds[0]), int(bounds[1])
#         for test_id in range(lower_bound, upper_bound + 1 ):
#             num_digits = len(str(test_id))
#             if num_digits % 2 != 0:
#                 continue 
#             half_len = num_digits// 2
#             test_id_lst = [int(x) for x in str(test_id)]
#             if test_id_lst[:half_len] == test_id_lst[half_len:]:
                
#                 summed_invalid_ids += test_id

#     print(summed_invalid_ids)

# Part B naive solution:
summed_invalid_ids = 0
with open("input_b_day2.txt", "r") as f:
    all_ids = f.readlines()[0].rstrip()
    # all_ids = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124".rstrip()
    id_ranges = all_ids.split(",")
    for id_range in id_ranges:
        
        bounds = id_range.split("-")
        lower_bound, upper_bound = int(bounds[0]), int(bounds[1])
        for current_id in range(lower_bound, upper_bound + 1 ):
            current_id = str(current_id)
            id_is_valid = True
            half_len = len(current_id) // 2
            window_size = 1
            pattern = current_id[:window_size]
            i = 0
            while i*window_size < len(current_id) and window_size < half_len + 1:
                if current_id[i* window_size : window_size + i*window_size] != pattern:
                    i = 0
                    window_size += 1
                    pattern = current_id[:window_size]
                    id_is_valid = True
                else:
                    id_is_valid = False
                i += 1
            if not id_is_valid:
                summed_invalid_ids += int(current_id)
    print(summed_invalid_ids)







# summed_invalid_ids = 0
# with open("input_b_day2.txt", "r") as f:
#     all_ids = f.readlines()[0].rstrip()
#     # all_ids = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124".rstrip()
#     id_ranges = all_ids.split(",")
#     for id_range in id_ranges:
        
#         bounds = id_range.split("-")
#         lower_bound, upper_bound = int(bounds[0]), int(bounds[1])
#         for current_id in range(lower_bound, upper_bound + 1 ):
#             # print(f"The id to check: {current_id}")
#             shortest_pattern = [str(current_id)[0]]
#             current_pattern = [str(current_id)[0]]
#             pattern_pointer = 0
#             id_is_not_valid = False

            
#             for digit in str(current_id)[1:]:
#                 # print(f"THe current pattern: {current_pattern}")
#                 # print(f"The shortest pattern is: {shortest_pattern}")
#                 # print(f"The current digit is: {digit}")
#                 # print(f"The pointer is at idx: {pattern_pointer}")
#                 # print(f" is digit equal to shortest pattern at idx: {digit == shortest_pattern[pattern_pointer]}")


#                 if digit == shortest_pattern[pattern_pointer]:
#                     if pattern_pointer == len(shortest_pattern) - 1:
#                         id_is_not_valid = True
#                         pattern_pointer = 0
#                     elif pattern_pointer < len(shortest_pattern) - 1:
#                         pattern_pointer += 1

#                 else:
#                     pattern_pointer = 0
#                     shortest_pattern = [digit for digit in current_pattern]
#                     shortest_pattern.append(digit)
#                     id_is_not_valid = False
                
#                 current_pattern.append(digit)
                
#             if id_is_not_valid:
#                 summed_invalid_ids += current_id
#     print(summed_invalid_ids)
                
                
                
                



# # naive approach: we take the first element check if that is the pattern if not we check the first two and continue until we reach the halfway point

# # save the shortest possible pattern
# # while the first digit corresponds, check the next pattern position 
# # at the same time append the current pattern