# Systems Engineering - Memcached Performance Benchmarking

## What We Were Asked To Do

The objective of this project was to design and automate a performance benchmarking environment for Memcached. We were tasked with measuring the throughput and latency of Memcached read requests under varying load conditions.

To achieve this, we had to set up a reproducible, automated testing environment utilizing two isolated Docker containers:


* **Container 1 (Server):** Based on Ubuntu 16.04 LTS, running an SSH server exposed on port `20022`. We were required to compile and install Memcached v1.4.33 from source. The container had to run as a non-root user (`id=1000`) for security.
* **Container 2 (Client):** Based on Ubuntu 16.04 LTS, running an SSH server exposed on port `10022`. This container hosted the benchmark client (`mcperf`), the experiment automation tool (`dude`), and the statistical plotting tool (`R`). It also ran as a non-root user.

Finally, we needed to generate visual representations of our findings by plotting XY graphs showing Throughput vs. Latency using the `R` lattice library.

---
## How We Did It (The Workflow)

We were provided a fully automated pipeline that executes the entire experiment with minimal manual intervention. The workflow operates as follows:


1. **Orchestration:** We use `docker compose up -d` to launch both the server and client containers in the background, establishing the necessary network for them to communicate.
2. **Execution Trigger:** We trigger the main experiment script (`run.sh`) by connecting to the client container via SSH (`ssh ubuntu@127.0.0.1 -p 10022 "./run.sh"`).
3. **Automated Benchmarking:** Inside the script, we utilize the `dude run` command. This command automatically SSHs into the server container to start the Memcached daemon. Immediately after, it launches the `mcperf` benchmark client locally.
4. **Data Extraction:** As the benchmark runs, we capture the raw output and use text manipulation tools (like `cut`) to isolate the critical metrics: "Response rate" and "Response time [ms] avg".
5. **Summarization & Visualization:** We execute `dude sum` to aggregate the extracted data points into a clean format. We then run an R script (`Rscript graphs.R`) to parse this summary and generate the final PDF plots.
6. **Teardown:** We securely copy the generated PDF graphs back to our host machine using `scp`, and then cleanly destroy the environment using `docker compose down`.

---

## Tools & Technologies Used

* **Memcached (v1.4.33):** The high-performance, distributed memory object caching system that we built from source to serve as our benchmarking target.
* **mcperf:** The dedicated memcached workload generator used to stress-test the server and measure its performance capabilities.
* **Docker & Docker Compose:** Containerization tools used to create isolated, identical, and reproducible virtual environments for the client and server.
* **Dude:** A lightweight experiment framework utilized to script the workflow, manage SSH connections, and extract specific data dimensions (rate and time).
* **R & Lattice Library:** A statistical computing language and visualization package used to plot beautiful, publication-ready graphs of the benchmark results.

---

## 👤 Author
**Md Ahsanul Bari (Romi)**

