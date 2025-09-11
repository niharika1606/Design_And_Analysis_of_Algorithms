#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 21 12:10:40 2025

@author: mksss
"""
#--------Take input of size of graph(number of connections)-----------
flag=False
while not flag:
    try:
        V=int(input("Enter size of graph"))
        flag=True
    except:
        print("Please enter a valid character")
#---------Take input of array----------
arr=[]
flag=False
i=maxi=0
print("Enter the graph in the form: node1, node2, distance")
while i<V:
    try:
        print("Enter element ",i)
        u=list(map(int,input().split()))
        arr.append(u)
        i+=1
        maxi=max(maxi,u[0])#----------check the maximum node-------------
        maxi=max(maxi,u[1])#--------check the maximum node-----------
    except:
        print("Please append a correct graph data\n current array:",arr)
maxi+=1
#------------find the ultimate parent of node-----------
def findpar(par,x):
    if par[x]==x:
        return x
    par[x]=findpar(par,par[x])
    return par[x]
#------------if there is no connection, connect the edges and mark connection-------------
def union(x,y,par,size):
    parx=findpar(par,x)
    pary=findpar(par,y)
    if parx==pary:
        return False
    if size[parx]>size[pary]:
        par[pary]=parx
        size[parx]+=size[pary]
    else:
        par[parx]=pary
        size[pary]+=size[parx]
    return True
#-----------for each element, check if the nodes are connected and if not, connect it and calculate total weight-------
size=[1]*maxi
par=[i for i in range(maxi)]
total=0
res=[]
arr=sorted(arr,key=lambda x:(x[2], x[1]) )
for u,v,w in arr:
    if union(u,v,par,size):
        res.append([u,v,w])#--------if connection is made, append the nodes to resulting array-----------
        total+=w
print("Final graph:",res)#------print final result------
print("minimum Spanning Tree:",total)#------print mst--------
        