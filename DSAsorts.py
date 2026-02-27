#
# Data Structures and Algorithms COMP1002
#
# Python file to hold all sorting methods
#

def bubbleSort(A):
    def bubbleSort(A):

    n = len(A)

    for p in range(n - 1):

        swapped = False

        for i in range(n - 1 - p):

            if A[i] > A[i + 1]:

                temp = A[i]
                A[i] = A[i + 1]
                A[i + 1] = temp

                swapped = True

        if swapped == False:
            return
    
def insertionSort(A):
    ...

        
def selectionSort(A):
    ...

def mergeSort(A):
    """ mergeSort - front-end for kick-starting the recursive algorithm
    """
    ...

def mergeSortRecurse(A, leftIdx, rightIdx):
    ...

def merge(A, leftIdx, midIdx, rightIdx):
    ...

def quickSort(A):
    """ quickSort - front-end for kick-starting the recursive algorithm
    """
    ...

def quickSortRecurse(A, leftIdx, rightIdx):
    ...

def doPartitioning(A, leftIdx, rightIdx, pivotIdx):
    ...


