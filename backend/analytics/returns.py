def daily_returns(values):
    returns = []
    for i in range(1, len(values)):
        returns.append((values[i] - values[i-1])/values[i-1])
    return returns


def total_return(values):
    return (values[-1] - values[0])/values[0]

def time_weighted_return(values, flows):
    r = 1
    for i in range(1, len(values)):
        r *= (1 + (values[i]-values[i-1]-flows[i])/values[i-1])
    return r - 1

def growth_index(values, flows):
    r = 1
    index = [1]
    for i in range(1, len(values)):
        r *= (1 + (values[i]-values[i-1]-flows[i])/values[i-1])
        index.append(r)
    return index
