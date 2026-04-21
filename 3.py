N = int(input("Введите количество элементов N: "))
A = list(map(int, input("Введите элементы массива через пробел: ").split()))

if len(A) != N:
    print("Ошибка: количество введённых элементов не совпадает с N.")
else:
    max_index = 0
    min_index = 0

    for i in range(1, N):
        if A[i] > A[max_index]:
            max_index = i
        if A[i] < A[min_index]:
            min_index = i

    left = min(max_index, min_index) + 1
    right = max(max_index, min_index)

    negative_sum = 0
    for i in range(left, right):
        if A[i] < 0:
            negative_sum += A[i]

    print("Сумма отрицательных элементов между максимальным и минимальным:", negative_sum)