import argparse
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from sys import exit

class benchmark:
    def __init__(self, name):
        self.algo_name = name
        self.input_size = []
        self.element_size = []
        self.time = []
        self.swap_read = []
        self.swap_write = []

    def add_values(self, values, contains_swaps):
        self.input_size.append(values[0])
        self.element_size.append(values[1])
        self.time.append(values[2])

        if contains_swaps:
            try:
                self.swap_read.append(values[3])
                self.swap_write.append(values[4])
            except:
                print("No swap values found")
                exit(1)



def plot(data, args):
    for benchmark in data:
        if args.sort and "SHUFFLE" in benchmark.algo_name:
            continue

        if args.shuffle and "SORT" in benchmark.algo_name:
            continue

        x = benchmark.element_size[0] if args.esize else benchmark.input_size[0]
        y_vals = np.asarray(benchmark.swap_read) + np.asarray(benchmark.swap_write) if args.swaps else benchmark.time
        min = np.min(y_vals, axis=0)
        max = np.max(y_vals, axis=0)
        y = np.median(y_vals, axis=0)

        # plot median with shaded spread
        line, = plt.plot(x, y, marker="o", markersize=3, label=benchmark.algo_name)
        plt.fill_between(x, min, max, color=line.get_color(), alpha=0.2, linewidth=0)

    plt.xlabel("Element size (bytes)" if args.esize else "Number of elements")
    plt.ylabel("Bytes swapped" if args.swaps else "Running time (seconds)")
    plt.xscale("log")
    plt.yscale("log")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    if args.png:
        plt.savefig("plot.png", dpi=200)
    plt.show()


def plot_speedup(data, args):
    baseline = []
    found_baseline = False

    for benchmark in data:
        if benchmark.algo_name == args.speedup:
            baseline = benchmark
            found_baseline = True
            break

    for benchmark in data:
        if args.sort and "SHUFFLE" in benchmark.algo_name:
            continue
        
        if args.shuffle and "SORT" in benchmark.algo_name:
            continue

        if not found_baseline or benchmark is baseline:
            baseline = benchmark
            found_baseline = True
            continue

        x = benchmark.element_size[0] if args.esize else benchmark.input_size[0]
        y = np.median(baseline.time, axis=0) / np.median(benchmark.time, axis=0)
        print("Median: " + str(np.median(y)) + "Max: " + str(np.max(y)) + ", Min: " + str(np.min(y)))
        plt.plot(x, y, marker="o", markersize=3, label=benchmark.algo_name)

    plt.title("Median speedup with " + baseline.algo_name + " as baseline")
    plt.xlabel("Element size (bytes)" if args.esize else "Number of elements")
    plt.ylabel("Speedup")
    plt.xscale("log")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    if args.png:
        plt.savefig("plot.png", dpi=200)

    plt.show()
    return

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", nargs="?", type=Path, default=Path("./"), help="Directory containing benchmark files")
    parser.add_argument("--esize", action="store_true", help="Plot element size instead of input size")
    parser.add_argument("--shuffle", action="store_true", help="Only plot shuffling algorithms")
    parser.add_argument("--sort", action="store_true", help="Only plot sorting algorithms")
    parser.add_argument("--swaps", action="store_true", help="Plot bytes swapped instead of running time")
    parser.add_argument("--png", action="store_true", help="Save plot as png")
    parser.add_argument("--speedup", nargs="?", const="", metavar="ALGORITHM", help="Plot speedup against ALGORITHM")
    args = parser.parse_args()

    algo_benchmarks = {} # store benchmarks for each algorithm

    files = args.directory.glob("*run?.out") # grab all .out files (skip warmup runs)

    for file in files:
        name = file.name.partition("_")[0] # extract algo name

        # add a new object if we haven't seen the algo
        if algo_benchmarks.get(name) is None:
            algo_benchmarks[name] = benchmark(name)

        # read out measurements and store in benchmark object
        algo_benchmarks[name].add_values(np.loadtxt(file, unpack=True, ndmin=2), args.swaps)

    if args.speedup is not None:
        plot_speedup(algo_benchmarks.values(), args)
    else:
        plot(algo_benchmarks.values(), args)
    

main()
