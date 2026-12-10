import sys
input = sys.stdin.readline

while True:
    words = input().rstrip('\n')
    stack = []

    if words == ".":
        break
    else:
        for word in words:
            if word == '(' or word == '[':
                stack.append(word)
            elif word == ')':
                if not stack or stack[-1] != '(':
                    print("no")
                    break
                stack.pop()
            elif word == ']':
                if not stack or stack[-1] != '[':
                    print("no")
                    break
                stack.pop()
        else:
            if len(stack) == 0:
                print("yes")
            else:
                print("no")
