import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

def step_63():
    data = pd.read_csv('max_N_CW_nu2.245_steps_63_COD.txt', sep='\s+', header=None)
    data = pd.DataFrame(data)
    x = data[0]
    y = data[1]
    return x, y

def step_628():
    data = pd.read_csv('max_N_CW_nu2.245_steps_628_COD.txt', sep='\s+', header=None)
    data = pd.DataFrame(data)
    x = data[0]
    y = data[1]
    return x, y

def step_6284():
    data = pd.read_csv('max_N_CW_nu2.245_steps_6284_COD.txt', sep='\s+', header=None)
    data = pd.DataFrame(data)
    x = data[0]
    y = data[1]
    return x, y

def step_62832():
    data = pd.read_csv('max_N_CW_nu2.245_steps_62832_COD.txt', sep='\s+', header=None)
    data = pd.DataFrame(data)
    x = data[0]
    y = data[1]
    return x, y
    
def step_125664():
    data = pd.read_csv('max_N_CW_nu2.245_steps_628319_COD.txt', sep='\s+', header=None)
    data = pd.DataFrame(data)
    x = data[0]
    y = data[1]
    return x, y

def comparison_plot():
    x_63, y_63 = step_63()
    x_628, y_628 = step_628()
    x_6284, y_6284 = step_6284()
    x_62832, y_62832 = step_62832()
    x_125664, y_125664 = step_125664()

    y_diff_1 = abs(abs(y_125664)-abs(y_62832))
    y_diff_2 = abs(abs(y_62832)-abs(y_6284))
    y_diff_3 = abs(abs(y_6284)-abs(y_628))
    y_diff_4 = abs(abs(y_628)-abs(y_63))

    fig, ax = plt.subplots(figsize=(12, 7))
    #fig = plt.figure()
    #ax = fig.add_subplot(111)
    ax.plot(x_125664, y_diff_1/y_125664, 'o', markersize=5,  
        label=r'$|y(d\phi_y =0.01 mrad) - y(d\phi_y =0.1 mrad)| / |y(d\phi_y=0.01 mrad)|$', color='red', alpha=0.7)
    ax.plot(x_125664, y_diff_2/y_62832,  's', markersize=5,  
        label=r'$|y(d\phi_y =0.1 mrad) - y(d\phi_y =1 mrad)| / |y(d\phi_y=0.1 mrad)|$',  color='blue', alpha=0.7)
    ax.plot(x_125664, y_diff_3/y_6284,   '^', markersize=5,  
        label=r'$|y(d\phi_y =1 mrad) - y(d\phi_y =10 mrad)| / |y(d\phi_y=1 mrad)|$',   color='orange', alpha=0.7)
    ax.plot(x_125664, y_diff_4/y_628,    'D', markersize=5,  
        label=r'$|y(d\phi_y =10 mrad) - y(d\phi_y =100 mrad)| / |y(d\phi_y=10 mrad)|$', color='green', alpha=0.7)

    def smooth(y, w=5):
        return np.array([np.median(y[max(0,i-w):i+w]) for i in range(len(y))])

    ax.plot(x_125664, smooth(y_diff_1/y_125664), '-', linewidth=2, color='red',   alpha=0.9)
    ax.plot(x_125664, smooth(y_diff_2/y_62832),  '-', linewidth=2, color='blue', alpha=0.9)
    ax.plot(x_125664, smooth(y_diff_3/y_6284),   '-', linewidth=2, color='orange',  alpha=0.9)
    ax.plot(x_125664, smooth(y_diff_4/y_628),    '-', linewidth=2, color='green',   alpha=0.9)

    ax.set_yscale('log')
    ax.grid(True, which='major', color='0.85', linestyle='-')
    ax.grid(True, which='minor', color='0.93', linestyle='--', alpha=0.5)
    ax.legend(loc='lower right', fontsize=12, framealpha=0.95)
    ax.set_xlabel(r'$N$', fontsize=15)
    ax.set_ylabel(r'Relative Convergence Error $\frac{|y_{co}^{max}(d\phi_y) - y_{co}^{max}(d\phi_y^{\prime})|}{|y_{co}^{max}(d\phi_y)|}$', fontsize=15)
    plt.tight_layout()
    plt.savefig('convergence_plot.png', dpi=300)
    return

if __name__=="__main__":
    comparison_plot()
