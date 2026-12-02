if __name__ == "__main__":
    # roygbv is the continuous order...
    # program example: obbvb
    # roygbvroygbvroygbvroygbvroygbvroygbvroygbv
    #  ^  ^     ^^    ^

    with open("input.txt") as f:
        i = f.readline().strip()
        ls = ['r', 'o', 'y', 'g', 'b', 'v']
        pc = ls.index(i[0]) if i[0] != 'r' else 6
        pl = i[0]
        for l in i[1:]:
            print(f'letter: {l}')
            print(f'pointer: {pc}')
            if ls.index(l) > ls.index(pl):
                print("next letter index bigger than prev!")
                pc += ls.index(l) - ls.index(pl)
            elif ls.index(l) == ls.index(pl):
                print("next letter index equal to prev!")
                pc += 6
            elif ls.index(l) < ls.index(pl):
                print("next letter index less than prev!")
                pc += 6 - (ls.index(pl) - ls.index(l))
            pl = l
        print(pc)
        