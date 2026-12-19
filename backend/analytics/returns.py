def daily_returns(values):
    returns = []
    for i in range(1, len(values)):
        returns.append((values[i] - values[i-1])/values[i-1])
    return returns


def total_return(values):
    return (values[-1] - values[0])/values[0]