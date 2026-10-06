def read_signal_from_file(filename):

    indices = []
    values = []

    with open(filename, "r") as file:


        file.readline()
        file.readline()


        N = int(file.readline().strip())


        for _ in range(N):

            line = file.readline().strip()

            parts = line.split()

            index = int(parts[0])
            value = float(parts[1])

            indices.append(index)
            values.append(value)

    return indices, values