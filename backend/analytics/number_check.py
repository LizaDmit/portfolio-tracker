import re


def unknown_numbers(text, facts):
    allowed = [facts["total_profit"]]
    for d in facts["drivers"]:
        allowed.append(d["profit"])
        text = text.replace(d["symbol"], "")
    text = text.replace(",", "")

    unknown = []
    for found in re.findall(r"[+-]?\d+\.?\d*", text):
        if float(found) not in allowed:
            unknown.append(found)
    return unknown