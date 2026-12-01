def get_combo_operand(op, reg_a, reg_b, reg_c):
    match op:
        case 1 | 2 | 3:
            return op
        case 4:
            return reg_a
        case 5:
            return reg_b
        case 6:
            return reg_c
        case 7:
            return None

def execute(instruction, operand, ind, reg_a, reg_b, reg_c):
    combo_operand = get_combo_operand(operand, reg_a, reg_b, reg_c)
    out = []
    match instruction:
        case 0:
            reg_a = int(reg_a / 2**(combo_operand))
        case 1:
            reg_b = operand ^ reg_b
        case 2:
            reg_b = combo_operand % 8
        case 3:
            if reg_a != 0:
                ind = operand
        case 4:
            reg_b = reg_b ^ reg_c
        case 5:
            out.append(combo_operand % 8)
        case 6:
            reg_b = int(reg_a / 2**(combo_operand))
        case _:
            reg_c = int(reg_a / 2**(combo_operand))
    return ind, reg_a, reg_b, reg_c, out

def run_program(a, b, c, prog_raw):
    program = [int(x) for x in prog_raw.split(',')]
    pointer = 0
    final_out = []
    while True:
        if pointer >= len(program):
            break
        curr_pointer = pointer
        pointer, a, b, c, out = execute(program[pointer], program[pointer+1], pointer, a, b, c)
        final_out += out
        if pointer == curr_pointer:
            pointer += 2
    return ','.join([str(x) for x in final_out])

# Part 1
run_program(59397658, 0, 0, '2,4,1,1,7,5,4,6,1,4,0,3,5,5,3,0')

# Part 2
