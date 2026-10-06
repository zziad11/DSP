def add_signals(signals):


    result = {}

    for indices, values in signals:
        for index, value in zip(indices, values):
            result[index] = result.get(index, 0) + value

    sorted_indices = sorted(result.keys())
    sorted_values = [result[index] for index in sorted_indices]

    return sorted_indices, sorted_values


def multiply_signal(indices, values, constant):


    new_values = [value * constant for value in values]

    return indices.copy(), new_values


def subtract_signals(signal1, signal2):


    indices1, values1 = signal1
    indices2, values2 = signal2

    result = {}

    for index, value in zip(indices1, values1):
        result[index] = result.get(index, 0) + value

    for index, value in zip(indices2, values2):
        result[index] = result.get(index, 0) - value

    sorted_indices = sorted(result.keys())
    sorted_values = [result[index] for index in sorted_indices]

    return sorted_indices, sorted_values

def shift_signal(indices, values, k):

    new_indices = [index - k for index in indices]

    return new_indices, values.copy()


def fold_signal(indices, values):


    new_indices = [-index for index in indices]

    paired = list(zip(new_indices, values))
    paired.sort()

    new_indices = [item[0] for item in paired]
    new_values = [item[1] for item in paired]

    return new_indices, new_values