import matplotlib.pyplot as plt 

def show_histogram(data): 
    plt.hist(data, bins=10)
    plt.title("fördeling av slumpmässinga värden")
    plt.xlabel("värde")
    plt.ylabel("Antal")
    plt.show()