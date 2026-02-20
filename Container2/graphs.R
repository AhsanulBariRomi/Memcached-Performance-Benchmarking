library(lattice)

# Load and rename columns
csvDataFrame <- read.table("output-throughput-latency/stats.csv", header=TRUE,
                           col.names = c("request_rate", "none", "throughput", "latency"))

# assigning response_rate 
csvDataFrame$response_rate <- csvDataFrame$throughput  

# Graph 1: Request Rate vs Response Rate (Throughput)
trellis.device("pdf", file="graph1.pdf", color=T, width=6.5, height=5.0)
xyplot(response_rate ~ request_rate, data=csvDataFrame, type="o",
       xlab="Request Rate (req/sec)", ylab="Response Rate (req/sec)",
       main="Response Rate vs Request Rate")
dev.off()

# Graph 2: Throughput vs Latency
trellis.device("pdf", file="graph2.pdf", color=T, width=6.5, height=5.0)
xyplot(latency ~ throughput, data=csvDataFrame, type="o",
       xlab="Throughput (req/sec)", ylab="Latency (ms)",
       main="Latency vs Throughput")
dev.off()
