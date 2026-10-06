from reader import read_signal_from_file

from operations import (
    add_signals,
    multiply_signal,
    subtract_signals,
    shift_signal,
    fold_signal
)


def ReadSignalFile(file_name):

    expected_indices = []
    expected_samples = []

    with open(file_name, 'r') as f:

        f.readline()
        f.readline()

        N = int(f.readline().strip())

        for _ in range(N):

            line = f.readline().strip()

            if not line:
                continue

            L = line.split()

            V1 = int(L[0])
            V2 = float(L[1])

            expected_indices.append(V1)
            expected_samples.append(V2)

    return expected_indices, expected_samples


def AddSignalSamplesAreEqual(
        userFirstSignal,
        userSecondSignal,
        Your_indices,
        Your_samples):

    if (
        userFirstSignal == 'Signal1.txt'
        and
        userSecondSignal == 'Signal2.txt'
    ):

        file_name = "add.txt"

    expected_indices, expected_samples = ReadSignalFile(
        file_name
    )

    if (
        len(expected_samples) != len(Your_samples)
        or
        len(expected_indices) != len(Your_indices)
    ):

        print(
            "Addition Test case failed, "
            "your signal have different length "
            "from the expected one"
        )

        return

    for i in range(len(Your_indices)):

        if Your_indices[i] != expected_indices[i]:

            print(
                "Addition Test case failed, "
                "your signal have different indices "
                "from the expected one"
            )

            return

    for i in range(len(expected_samples)):

        if abs(
            Your_samples[i] - expected_samples[i]
        ) < 0.01:

            continue

        else:

            print(
                "Addition Test case failed, "
                "your signal have different values "
                "from the expected one"
            )

            return

    print("Addition Test case passed successfully")


def SubSignalSamplesAreEqual(
        userFirstSignal,
        userSecondSignal,
        Your_indices,
        Your_samples):

    if (
        userFirstSignal == 'Signal1.txt'
        and
        userSecondSignal == 'Signal2.txt'
    ):

        file_name = "subtract.txt"

    expected_indices, expected_samples = ReadSignalFile(
        file_name
    )

    if (
        len(expected_samples) != len(Your_samples)
        or
        len(expected_indices) != len(Your_indices)
    ):

        print(
            "Subtraction Test case failed, "
            "your signal have different length "
            "from the expected one"
        )

        return

    for i in range(len(Your_indices)):

        if Your_indices[i] != expected_indices[i]:

            print(
                "Subtraction Test case failed, "
                "your signal have different indices "
                "from the expected one"
            )

            return

    for i in range(len(expected_samples)):

        if abs(
            Your_samples[i] - expected_samples[i]
        ) < 0.01:

            continue

        else:

            print(
                "Subtraction Test case failed, "
                "your signal have different values "
                "from the expected one"
            )

            return

    print("Subtraction Test case passed successfully")


def MultiplySignalByConst(
        User_Const,
        Your_indices,
        Your_samples):

    if User_Const == 5:

        file_name = "mul5.txt"

    expected_indices, expected_samples = ReadSignalFile(
        file_name
    )

    if (
        len(expected_samples) != len(Your_samples)
        or
        len(expected_indices) != len(Your_indices)
    ):

        print(
            "Multiply by "
            + str(User_Const)
            + " Test case failed, "
            "your signal have different length "
            "from the expected one"
        )

        return

    for i in range(len(Your_indices)):

        if Your_indices[i] != expected_indices[i]:

            print(
                "Multiply by "
                + str(User_Const)
                + " Test case failed, "
                "your signal have different indices "
                "from the expected one"
            )

            return

    for i in range(len(expected_samples)):

        if abs(
            Your_samples[i] - expected_samples[i]
        ) < 0.01:

            continue

        else:

            print(
                "Multiply by "
                + str(User_Const)
                + " Test case failed, "
                "your signal have different values "
                "from the expected one"
            )

            return

    print(
        "Multiply by "
        + str(User_Const)
        + " Test case passed successfully"
    )


def ShiftSignalByConst(
        Shift_value,
        Your_indices,
        Your_samples):

    if Shift_value == 3:

        file_name = "advance3.txt"

    elif Shift_value == -3:

        file_name = "delay3.txt"

    expected_indices, expected_samples = ReadSignalFile(
        file_name
    )

    if (
        len(expected_samples) != len(Your_samples)
        or
        len(expected_indices) != len(Your_indices)
    ):

        print(
            "Shift by "
            + str(Shift_value)
            + " Test case failed, "
            "your signal have different length "
            "from the expected one"
        )

        return

    for i in range(len(Your_indices)):

        if Your_indices[i] != expected_indices[i]:

            print(
                "Shift by "
                + str(Shift_value)
                + " Test case failed, "
                "your signal have different indices "
                "from the expected one"
            )

            return

    for i in range(len(expected_samples)):

        if abs(
            Your_samples[i] - expected_samples[i]
        ) < 0.01:

            continue

        else:

            print(
                "Shift by "
                + str(Shift_value)
                + " Test case failed, "
                "your signal have different values "
                "from the expected one"
            )

            return

    print(
        "Shift by "
        + str(Shift_value)
        + " Test case passed successfully"
    )


def Folding(
        Your_indices,
        Your_samples):

    file_name = "folding.txt"

    expected_indices, expected_samples = ReadSignalFile(
        file_name
    )

    if (
        len(expected_samples) != len(Your_samples)
        or
        len(expected_indices) != len(Your_indices)
    ):

        print(
            "Folding Test case failed, "
            "your signal have different length "
            "from the expected one"
        )

        return

    for i in range(len(Your_indices)):

        if Your_indices[i] != expected_indices[i]:

            print(
                "Folding Test case failed, "
                "your signal have different indices "
                "from the expected one"
            )

            return

    for i in range(len(expected_samples)):

        if abs(
            Your_samples[i] - expected_samples[i]
        ) < 0.01:

            continue

        else:

            print(
                "Folding Test case failed, "
                "your signal have different values "
                "from the expected one"
            )

            return

    print("Folding Test case passed successfully")


indices1, samples1 = read_signal_from_file(
    "signals/Signal1.txt"
)

indices2, samples2 = read_signal_from_file(
    "signals/Signal2.txt"
)


indicies, samples = add_signals(
    [
        (indices1, samples1),
        (indices2, samples2)
    ]
)

AddSignalSamplesAreEqual(
    "Signal1.txt",
    "Signal2.txt",
    indicies,
    samples
)


indicies, samples = subtract_signals(
    (indices1, samples1),
    (indices2, samples2)
)

SubSignalSamplesAreEqual(
    "Signal1.txt",
    "Signal2.txt",
    indicies,
    samples
)


indicies, samples = multiply_signal(
    indices1,
    samples1,
    5
)

MultiplySignalByConst(
    5,
    indicies,
    samples
)


indicies, samples = shift_signal(
    indices1,
    samples1,
    3
)

ShiftSignalByConst(
    3,
    indicies,
    samples
)


indicies, samples = shift_signal(
    indices1,
    samples1,
    -3
)

ShiftSignalByConst(
    -3,
    indicies,
    samples
)


indicies, samples = fold_signal(
    indices1,
    samples1
)

Folding(
    indicies,
    samples
)