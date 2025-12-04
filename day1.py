
import math

# part A    
dial_value = 50
zero_counts = 0

test= ["L68", "L30","R48", "L5", "R60", "L55", "L1", "L99"]

with open("input.txt", 'r', encoding='utf-8') as f:
    for line in f.readlines():
    # for line in test:
        rotation_value = int(line[1:]) if line[0] == 'R' else -int(line[1:])
        dial_value += rotation_value

        while dial_value < 0:
            dial_value += 100

        while dial_value > 99:
            dial_value = dial_value - 100
        
        if dial_value == 0:
            zero_counts += 1

print(f"The solution to part A is: {zero_counts}")


# part B            
dial_value = 50
clicks = 0

test= ["L68", "L30","R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"]

with open("input_b.txt", 'r', encoding='utf-8') as f:
    for line in f.readlines():
    # for line in test:
        rotation_value = int(line[1:]) if line[0] == 'R' else -int(line[1:])

        while rotation_value - 100 > 0:
            clicks += 1
            rotation_value -= 100
            is_clicked = True

        while rotation_value + 100 < 0:
            clicks += 1
            rotation_value += 100
            is_clicked = True

        is_clicked = dial_value == 0 
        
        dial_value += rotation_value
        
        if dial_value < 0:
            dial_value += 100
            if not is_clicked:
                clicks += 1

        elif dial_value > 99:
            dial_value -= 100
            if not is_clicked:
                clicks += 1
        
        elif dial_value == 0 and not is_clicked:
            clicks += 1
        
        

print(f"The solution to part B is: {clicks}")