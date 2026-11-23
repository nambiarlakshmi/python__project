def backtrack(path, numbers):
    if len(path) == 2:
        print(path)
        return
    for number in numbers:
        if number not in path:
            path.append(number)
            backtrack(path, numbers)
            path.pop()
backtrack([], [1, 0])