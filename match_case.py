def weekday(day):
    if day == '1':
        return "It's monday"
    elif day == '2':
        return "it's tuesday"
    else:
        return "Invalid day"


# print(weekday("1"))

def weekday2(day):
    match day:
        case 1:
            return "it's monday"
        case 2:
            return "it's tuesday"
        case _:
            return "invalid day"

print(weekday2(1))