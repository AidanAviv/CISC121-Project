##This is a human-made quick sort algorithm and was fed into ChatGPT for the final product.
##See the README for more information on AI usage

def sort(arr, start, end, parallelArr):
    #Base case
    if end <= start:
        return

    #Find pivot using part function
    pivot = part(arr, start, end, parallelArr)

    #Call the quicksort algorithm again with left and right sides respectively
    sort(arr, start, pivot - 1, parallelArr)
    sort(arr, pivot + 1, end, parallelArr)

def part (arr, start, end, parallelArr):
    #Default pivot to the end of array
    pivot = arr[end]
    #i will be used to iterate through the array
    i = start - 1

    #Iterate through array
    for j in range(start, end):
        if arr[j] < pivot:
            #Increment i by 1, swap around the values at index i and j
            i+=1
            arr[i], arr[j] = arr[j], arr[i]
            parallelArr[i], parallelArr[j] = parallelArr[j], parallelArr[i]
    #Final swap for final pivot point
    i+=1
    arr[i], arr[end] = arr[end], arr[i]
    parallelArr[i], parallelArr[end] = parallelArr[end], parallelArr[i]
    #Pivot location return
    return i

def crowdRanker():
    #User input, array for stop names, crowd counts
    crowdStops = 0
    nameArr = []
    numArr = []
    #Run until use stops
    while crowdStops != "DONE":
        #Call input
        crowdStops = input("Enter the stop names and crowd size in the following format: stop_name, crowd_size. Enter 'DONE' when finished\n")
        #Formatting error check
        if "," not in crowdStops:
            if crowdStops != "DONE":
                print("Formatting Error - Not Added")
        #If formatting correct add name to the array
        else:
            nameArr.append(crowdStops[:crowdStops.index(",")].strip())
            #Check that number is a whole number and add to array if so
            try:
                numArr.append(int(crowdStops[crowdStops.index(",")+1:].strip()))
            except ValueError:
                print("Formatting Error - Not Added")
    #Call the sort
    sort(numArr, 0, len(numArr)-1, nameArr)

crowdRanker()