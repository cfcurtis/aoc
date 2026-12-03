import operator

def parse_input(infile):
    with open(infile, "r") as f:
        return [int(line) for line in f.readlines()]

def both_parts(infile, p2=False):
    data = parse_input(infile)
    data.sort()
    top_unique = [0] * 3
    top_reps = [0] * 3
    op = operator.gt
    if p2:
        top_reps = [1e6] * 3
        op = operator.lt

    val = data[0]
    i = 1
    reps = 1
    while i < len(data):
        while i < len(data) and data[i] == val:
            reps += 1
            i += 1

        for r in range(3):
            if op(reps, top_reps[r]):
                top_reps.insert(r, reps)
                top_unique.insert(r, val)
                break

        if i < len(data):
            val = data[i]
            i += 1
            reps = 1

    print("Top three:", top_unique[:3])
    prod = 1
    for r in range(3):
        prod *= top_unique[r]
    print("Product:", prod)
        

if __name__ == "__main__":
    both_parts("input")
    both_parts("input", True)