print("File Workings")

# Given nums = [4, 2, 4, 1, 2, 5], remove duplicates in place while keeping first-seen order (explain why naive for x in nums: nums.remove(x) is a bug).

def unique():
    nums = [4, 2, 4, 1, 2, 5]
    newnumm = nums.set(nums)
    print(newnumm)

unique()