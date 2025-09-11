#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 21 11:51:58 2025

@author: mksss
"""

#-----------Take input of valid array----------------
flag=False
while not flag:
    try:
        arr=list(map(int,input("Enter an array").split()))
        flag=True
    except:
        print("Enter a valid array")
#-------implement bubblesort----------
def bubblesort(arr):
    swap=0
    cnt=0
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            cnt+=1 #count total comparisons done
            if arr[j]>arr[j+1]: #check if next element is greater
                swap+=1 #count total swappings done
                arr[j],arr[j+1]=arr[j+1],arr[j]
            print("In step ",cnt," the array: ",arr," total swappings: ",swap)
bubblesort(arr)
print("Sorted array:",arr)