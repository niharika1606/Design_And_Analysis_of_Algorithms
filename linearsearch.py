#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 21 11:30:52 2025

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
#----------take input of valid element to be searched---------
flag=False
while not flag:
    try:
        char=int(input("Enter element to be searched"))
        flag=True
    except:
        print("please enter a valid number")
#--------Iterate in array and check if element exists-----------
def linear(arr):
    flag=False
    for i in range(len(arr)):
        if arr[i]==char:
            print("element found at index ",i)
            flag=True
            break
#--------if array doesn't contain element, inform user-----------
    if not flag:
        print("element not found in string")
linear(arr)