def perm_alone(string):
    if len(string) == 1 or len(string) == 0:
        return 1
    perm_list = permute_string(string)
    perms = len(perm_list)
    for perm in perm_list:
        for i in range(0, len(perm)-1):
            if perm[i] == perm[i+1]:
                perms -= 1
                break
    return perms


def permute_string(string, prefix=''):
    permutations = []
    if string == '':
        return [prefix] 

    for i in range(0,len(string)):
        permutations += permute_string(string[:i]+string[i+1:], prefix+string[i])

    return permutations

print(perm_alone('aab'))
