def best3(lst):
    scores = {}
    leaders = []
    i = 0

    while i < len(lst):
        name, score = lst[i]

        if name not in scores:
            scores[name] = score
        elif scores[name] < score:
            scores[name] = score

        if len(scores) >= 3:
            new_leaders = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:3]
            if leaders != new_leaders:
                print(new_leaders)
                leaders = new_leaders
        i += 1
    return leaders

def main():
    lst = [ ('a', 14), ('b', 17), ('a', 15), ('b', 7),
            ('c', 16), ('e', 10), ('f', 14), ('e', 17),
            ('a', 13), ('c', 19), ('d', 15), ('b', 18),
            ('d', 11), ('a', 12), ('d', 10), ('d', 10) ]
    print('\n  Final winners:', best3(lst))


if __name__ == "__main__":
    main()
