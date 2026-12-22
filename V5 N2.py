def input_list():
    while True:
        s = input().split()
        usl = True

        for x in s:
            if x[0] == "-":
                x = x[1:]
            if not x.isdigit():
                usl = False
                break

        if usl and len(s) > 0:
            return list(map(int, s))

        print("Вы ввели что-то не то. Попробуйте еще раз.")


def remove_duplicates(list):
    result = []
    for i in range(len(list)):
        if list[i] not in list[:i]:
            result += [list[i]]
    return result


def main():
    N1 = input_list()
    N2 = input_list()
    N3 = input_list()

    def check(a):
        return a not in N2 and a not in N3

    l1 = list(filter(check, N1))
    l2 = remove_duplicates(l1)

    print(" - ".join(map(str, l2)))
    print(sum(l2) / len(l2))

main()