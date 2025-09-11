#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Aug 12 13:10:46 2025

@author: mksss
"""
import heapq
graph=[[[2,3],[1,4],[5,1]],[[2,1],[3,4],[5,2]],[[1,3]],[[2,1]],[],[[4,1]]]
v=6
cost=0
q=[[0,0,0]]
vis=[0]*(v)
vis[0]=1
par=[[-1,-1] for _ in range(v)]
par[0]=[0,0]
while q:
     i,j,k=heapq.heappop(q)
     if not vis[j]:
         par[j]=[k,i]
         cost+=i
         vis[j]=1
     for l,m in graph[j]:
       if not vis[l]:
           heapq.heappush(q,[m,l,j])
     print(cost,q)
print(cost)
print(par)