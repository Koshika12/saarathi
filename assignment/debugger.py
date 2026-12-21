def summarize(amounts, bucket=[]):
    for a in amounts:
        if a > 0:
            bucket.append(a)

    total = sum(amounts)
    average = total / len(amounts)

    return bucket, total, average
def summarize(amounts):
    bucket = []

    for a in amounts:
        if a > 0:
            bucket.append(a)

    total = sum(bucket)

    if len(bucket) > 0:
        average = total / len(bucket)
    else:
        average = 0

    return bucket, total, average


print(summarize([100, -20, 300]))
print(summarize([50, 60]))
