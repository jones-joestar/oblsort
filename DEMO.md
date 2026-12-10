```bash
tmux new -s seq
```

```bash
tmux new -s omp
```

```bash
tmux send-keys -t seq "cd ~/oblsort && docker run -v /tmp/sortbackend:/ssdmount --privileged -it --rm -v $PWD:/builder cppbuilder" C-m && \
tmux send-keys -t omp "cd ~/oblsort && docker run -v /tmp/sortbackend:/ssdmount --privileged -it --rm -v $PWD:/builder cppbuilder" C-m
```

```bash
tmux send-keys -t seq "mkdir -p /tmp/demo/applications && cp -r /builder/applications/sorting /tmp/demo/applications/ && cp -r /builder/osort /tmp/demo/ && cd /tmp/demo/applications/sorting && clear" C-m && \
tmux send-keys -t omp "mkdir -p /tmp/demo/applications && cp -r /builder/applications/sorting /tmp/demo/applications/ && cp -r /builder/osort /tmp/demo/ && cd /tmp/demo/applications/sorting && clear" C-m
```

```bash
tmux send-keys -t seq "sleep 1 && ./demo_sequential.sh" C-m && \
tmux send-keys -t omp "sleep 1 && ./demo_parallel.sh" C-m
```
