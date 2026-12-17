import matplotlib.pyplot as plt

def apply_style():
    plt.style.use("seaborn-v0_8-whitegrid")
    plt.rcParams["font.size"] = 11
    plt.rcParams["axes.titlesize"] = 14
    plt.rcParams["axes.titleweight"] = "bold"
    plt.rcParams["axes.spines.top"] = False
    plt.rcParams["axes.spines.right"] = False
