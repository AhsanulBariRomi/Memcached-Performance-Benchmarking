#!/bin/bash

echo "Starting the benchmarking experiment..."
dude run
if [ $? -ne 0 ]; then
    echo "Error: 'dude run' failed."
    exit 1
fi

echo "Summarizing the experiment results..."
dude sum
if [ $? -ne 0 ]; then
    echo "Error: 'dude sum' failed."
    exit 1
fi

echo "Generating performance graphs..."
Rscript graphs.R
if [ $? -ne 0 ]; then
    echo "Error: Failed to generate graphs."
    exit 1
fi

echo "Graphs generated successfully: graph1.pdf and graph2.pdf"
