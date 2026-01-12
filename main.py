# 28. SO‘ZLI IFODA HISOBLASH
nums = {
    "nol":0,"bir":1,"ikki":2,"uch":3,"to‘rt":4,"besh":5
}

a, op, b = input().split()

if op == "qo‘shish":
    print(nums[a] + nums[b])
elif op == "ko‘paytirish":
    print(nums[a] * nums[b])
