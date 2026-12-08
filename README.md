# Reproduction of Results and Parallelization of [Flexway O-Sort](https://dl.acm.org/doi/10.5555/3766078.3766466)
This project is a fork of the [original repository](https://github.com/odslib/oblsort) by the authors of the paper. The aim was to reproduce the results presented in the paper and develop a multithreaded version of the algorithm.

# Prerequisites
Only docker is required. If you want to compile natively instead, install cmake, ninja and intel sgx sdk. 

## How to build the builder docker image
```bash
docker build -t cppbuilder:latest ./tools/docker/cppbuilder
```

## How to enter the docker environment to run algorithms in enclave
```bash
docker run -v /tmp/sortbackend:/ssdmount --privileged -it --rm -v $PWD:/builder cppbuilder
```

# Benchmark the SGX sorting algorithms
```bash
cd applications/sorting
./algo_runner.sh
```
If your machine doesn't support SGX, run in simulation mode:
```bash
cd applications/sorting
SGX_MODE=SIM ./algo_runner.sh
```

The runner builds the configured algorithms once, then runs six sweeps in
shuffled order. Each algorithm receives the same generated input for a given
element count in every sweep. Progress is printed to the console, and timings
are saved to `benchmark_output` at the repository root. Files ending in
`_run1_warmup.out` record the warm-up. Use runs 2 through 6 for comparisons.

Set `MIN_SIZE`, `MAX_SIZE`, `STEP_RATIO`, or `CORE_ID` in the environment or set the default values in `applications/sorting/algo_runner.sh` to adjust the input sizes or CPU affinity. You can also set the enclave size and element size. Pass `1` to also print timing rows to the console.

## Benchmark results
The benchmark results of the reproduction and the parallel version can be found on the `results` branch in `benchmark_output/`. They were run on an IBM cloud virtual server instance using the bx3dc-8x40 profile (SGX support, 8 cores, 40GB RAM). Use the `plot.py` script to plot results.

