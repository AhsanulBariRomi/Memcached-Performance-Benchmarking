# Systems Engineering - Memcached Performance Benchmarking

## What We Were Asked To Do

The objective of this project was to design and automate a performance benchmarking environment for Memcached. We were tasked with measuring the throughput and latency of Memcached read requests under varying load conditions.

To achieve this, we had to set up a reproducible, automated testing environment utilizing two isolated Docker containers:



* **Container 1 (Server):** Based on Ubuntu 16.04 LTS, running an SSH server exposed on port `20022`. We were required to compile and install Memcached v1.4.33 from source. The container had to run as a non-root user (`id=1000`) for security.
* **Container 2 (Client):** Based on Ubuntu 16.04 LTS, running an SSH server exposed on port `10022`. This container hosted the benchmark client (`mcperf`), the experiment automation tool (`dude`), and the statistical plotting tool (`R`). It also ran as a non-root user.

Finally, we needed to generate visual representations of our findings by plotting XY graphs showing Throughput vs. Latency using the `R` lattice library.
