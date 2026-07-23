# -*- coding: utf-8 -*-
"""파이썬 반복문 예제"""


def for_example():
    print("[for문 예제]")
    for i in range(1, 6):
        print(f"{i}번째 반복")



def while_example():
    print("\n[while문 예제]")
    count = 1
    while count <= 5:
        print(f"count = {count}")
        count += 1



def break_continue_example():
    print("\n[break / continue 예제]")
    for i in range(1, 11):
        if i == 3:
            continue
        if i == 8:
            break
        print(f"i = {i}")


if __name__ == "__main__":
    for_example()
    while_example()
    break_continue_example()
