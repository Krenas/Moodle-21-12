def change(t):
    if t == "":
        return t
    return t[0].upper()+t[1:]


def main():
    while True:
        N = input()
        if N.isdigit():
            N = int(N)
            break
        print("Вы ввели что-то не то. Попробуйте еще раз.")

    L = list(map(change, input().split(": ")))

    def check(a):
        return len(a) >= N and len(a) % 3 != 0

    L = list(filter(check, L))

    if len(L) > 0:
        print(" - ".join(L))
    else:
        print("Подходящих слов нет")


main()