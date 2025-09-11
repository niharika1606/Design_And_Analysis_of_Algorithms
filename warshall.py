#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Aug 12 11:50:43 2025

@author: mksss
"""
v=6
matrix=[[float('inf')]*(v) for _ in range(v)]
graph=[[[2,3],[1,4],[5,1]],[[2,1],[3,4],[5,2]],[[1,3]],[[2,1]],[],[[4,1]]]
for i in range(v):
    for l,m in graph[i]:
        matrix[i][l]=m
print("Before Applying krushkal",matrix)
for i in range(v):
    matrix[i][i]=0
for i in range(v):
    for j in range(v):
        for k in range(v):
            if matrix[i][k]!=float('inf') and matrix[k][j]!=float('inf') and matrix[i][j]>matrix[i][k]+matrix[k][j]:
                matrix[i][j]=matrix[i][k]+matrix[k][j]
print("After Applying Krushkal",matrix)