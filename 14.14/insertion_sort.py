def insertion_sort(a_list):
    for i in range(1, len(a_list)):
        item, loc = a_list[i], i
        while loc - 1 >= 0 and a_list[loc - 1] > item:
            a_list[loc] = a_list[loc - 1]
            loc -= 1
        a_list[loc] = item


if __name__ == '__main__':
    size = int(input())
    a = []
    for i in range(0, size):
        a.append(int(input()))
    # call bubble_sort function on a
    insertion_sort(a)
    print(a)