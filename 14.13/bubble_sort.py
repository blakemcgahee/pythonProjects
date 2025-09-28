def bubble_sort(a_list):
    for i in range(0, len(a_list)): # n passes
        for j in range(0, len(a_list)): # for each pass, start from the beginning of the list
            # compare two adjacent items
            if j + 1 < len(a_list) and a_list[j] > a_list[j + 1]:
                # if two adjacent items out of order, swap
                a_list[j], a_list[j + 1] = a_list[j + 1], a_list[j]

if __name__ == '__main__':
    size = int(input())
    a = []
    for i in range(0, size):
        a.append(int(input()))
    # call bubble_sort function on a
    bubble_sort(a)
    print(a)