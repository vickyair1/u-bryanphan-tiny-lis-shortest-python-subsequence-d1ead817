import bisect, glob
for line in list(open(glob.glob('/input/*')[0]))[2: : 2]:
    rows = []
    for token in [int(token) for token in line.split()]: rows[bisect.bisect(rows, token - 1): bisect.bisect(rows, token - 1) + 1] = token,
    print(len(rows), file = open(glob.glob('/input/*')[0].replace('in','out'),'a'))