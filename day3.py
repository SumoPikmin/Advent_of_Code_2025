total_joltage = 0

#Test

with open("input_a_day3.txt", "r") as f:
    for bank in  f.readlines():
    # for bank in banks:
        current_joltage = [0,0]
        bank = bank.rstrip()
    
        for idx, battery in enumerate(bank):
            battery = int(battery)
            
            if current_joltage[0] == 0:
                current_joltage[0] = battery
                current_joltage[1] = 0
                continue

            elif battery > current_joltage[0] and (idx + 1) < len(bank):
                current_joltage[0] = battery
                current_joltage[1] = 0
                continue

            elif current_joltage[1] == 0: 
                current_joltage[1] = battery
                continue

            elif battery > current_joltage[1]:
                current_joltage[1] = battery
                continue
    
        # print(f"The final joltage{current_joltage}")

        total_joltage += int("".join(map(str, current_joltage)))

# print(total_joltage)
        

#PART B:
# use an index pointer to check a postiion with the current battery
# check if the current number is bigger than the first number and they are 11 more number
# if yes replace and reset all other numbers, otherwise check for the second number and if there are 10 more numbers and iterate through like this use a list to keep track of jolting numbers and highest seen number

total_joltage = 0

banks = ["654321111111", "987654321111111", "811111111111119", "234234234234278", "818181911112111"]

with open("input_b_day3.txt", "r") as f:
    for bank in  f.readlines():
    # for bank in banks:
        current_joltage = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        bank = bank.rstrip()
    
        for idx, battery in enumerate(bank):
            battery_processed = False
            pointer_idx = 0
            battery = int(battery)
            
            while pointer_idx < 12 and not battery_processed:
                if (current_joltage[pointer_idx] == 0 or battery > current_joltage[pointer_idx]) and (idx + (11- pointer_idx)) < len(bank) :
                    current_joltage[pointer_idx] = battery
                    current_joltage[pointer_idx + 1:] = [0 for _ in range(11 - pointer_idx)]
                    battery_processed = True
                pointer_idx += 1
        # print(f" This is the current joltage: {current_joltage}")
        
        total_joltage += int("".join(map(str, current_joltage)))

    
    print(f"The final joltage: {total_joltage}")
