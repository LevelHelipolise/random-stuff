def hamming(n):
    hammers={1}
    multipliers=[2,3,5]
    while len(hammers)<n*5:
        hammers.update([i*j for i in hammers for j in multipliers])
    hammers=sorted(list(hammers))
    return hammers[n-1]
#really bad solution but it works so dont compllain at all