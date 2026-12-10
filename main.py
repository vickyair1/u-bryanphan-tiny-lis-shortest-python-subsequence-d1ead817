import bisect, glob
y = open(glob.glob('/input/*')[0].replace('in','out'),'w')
for line in list(open(glob.glob('/input/*')[0]))[2::2]:
    rows = []
    for token in [int(token) for token in line.split()]:start = bisect.bisect(rows, token - 1); rows[start:start + 1] = token,
    print(len(rows), file=y)