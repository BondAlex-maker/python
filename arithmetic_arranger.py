def arithmetic_arranger(problems, show_answers=False):
    dashes = []
    first_operands = []
    second_operands = []
    signs = []
    answers = []
    if len(problems) > 5:
        raise ValueError('Error: Too many problems.')
    for problem in problems:
        split_problem = problem.split(' ')
        if split_problem[1] != '-' and split_problem[1] != '+':
            raise ValueError("Error: Operator must be '+' or '-'.")
        if not split_problem[0].isdigit() or not split_problem[2].isdigit():
            raise ValueError('Error: Numbers must only contain digits.')
        if len(split_problem[0]) > 4 or len(split_problem[2]) > 4:
            raise ValueError('Error: Numbers cannot be more than four digits.')
        if len(split_problem[0]) > len(split_problem[2]):
            dashes.append('-' * (len(split_problem[0]) + 2))
        else:
            dashes.append('-' * (len(split_problem[2]) + 2))
        first_operands.append(split_problem[0])
        second_operands.append(split_problem[2])
        signs.append(split_problem[1])
        if show_answers:
            answer = 0
            if split_problem[1] == '+':
                answer = int(split_problem[0]) + int(split_problem[2])
            elif split_problem[1] == '-':
                answer = int(split_problem[0]) - int(split_problem[2])
            answers.append(answer)
    result_list = [[], [], []]
    if show_answers:
        result_list.append([])
    i = 0
    for underscore in dashes:
        result_list[0] += ' ' * (len(underscore) - len(first_operands[i])) + first_operands[i] + ' ' * 4
        result_list[1] += signs[i] + ' ' + ' ' * (len(underscore) - len(second_operands[i]) - 2) + second_operands[i] + ' ' * 4
        result_list[2] += underscore + ' ' * 4
        if show_answers:
            result_list[3] += ' ' * (len(underscore) - len(str(answers[i]))) + str(answers[i]) + ' ' * 4
        i = i+1
    result = ''.join(result_list[0]).rstrip(' ') + '\n' + ''.join(result_list[1]).rstrip(' ') + '\n' + ''.join(result_list[2]).rstrip(' ')
    if show_answers:
        result += '\n' + ''.join(result_list[3]).rstrip(' ')
    return result

# print(f'\n{arithmetic_arranger(["32 + 698", "3801 - 2", "45 + 43", "123 + 49"])}')
print(f'{arithmetic_arranger(["98 + 3g5", "3801 - 2", "45 + 43", "123 + 49"])}')