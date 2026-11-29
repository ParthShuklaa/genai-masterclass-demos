from core import cosine

if __name__ == '__main__':
    A = [1, 2]
    B = [2, 4]
    C = [1, 0]
    D = [0, 1]

    for label, first, second in [('A and B', A, B), ('A and C', A, C),
                                 ('C and D', C, D)]:
        print(f'{label}: {cosine(first, second):.3f}')
