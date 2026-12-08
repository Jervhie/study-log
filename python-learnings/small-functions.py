def cleanString(dataType):
    return type(dataType).__name__

def sumValues(arr):
    if isinstance(arr, list) == False: return 'Value must be iterable'
    # total = 0
    # for i in arr:
    #     total = total + i
    # return total
    return sum(arr)

def filterList(arr, statement): #This accepts only list and condition statement function. Returns a new filtered list that passes (true) on the condition statement.
   return [i for i in arr if(statement(i))]

def groupItems(arr, groupBy): #This accepts only a list and a count to group. Returns a list of tuples that is gruouped based on count. 
    if cleanString(groupBy) != 'int': return "Invalid parameter count"
    grouped = []
    i = 0
    while i < len(arr):
        group = []
        for j in range(groupBy):
            if i >= len(arr): break
            group.append(arr[i])
            i = i + 1
        grouped.append(group)
    return grouped

def sortRecords(records):
    return sorted(records)


print(sortRecords([2,1,5]))

