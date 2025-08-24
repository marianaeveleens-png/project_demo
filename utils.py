from matplotlib import pyplot as plt
import numpy as np

def plot_hist(mean,std,dist="Normal",bins=100,N=1000):
    fig = plt.figure(figsize=(10,6))
    if dist == "Normal":
        data = np.random.normal(mean,std,N)
    else:
        data = np.random.uniform(mean,std,N)
    plt.hist(data,bins=30,alpha=0.5)
    plt.title(f'Histogram with mean = {mean} and std = {std}')
    plt.xlabel('Values')
    plt.ylabel('Frequency')
    return fig

def plot_gaussain_dist(mean,std,bins=100,N=1000):
    fig = plt.figure(figsize=(10,6))
    data = np.random.normal(mean,std,N)
    plt.hist(data,bins=30,alpha=0.5)
    plt.title(f'Histogram with mean = {mean} and std = {std}')
    plt.xlabel('Values')
    plt.ylabel('Frequency')
    return 

def plot_uniform_dist(a,b,bins=100,N=1000):
    fig = plt.figure(figsize=(10,6))
    data = np.random.normal(a,b,N)
    plt.hist(data,bins=30,alpha=0.5)
    plt.title(f'Histogram with a = {a} and b = {b}')
    plt.xlabel('Values')
    plt.ylabel('Frequency')
    return fig