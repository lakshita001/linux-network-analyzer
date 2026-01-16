#!/bin/bash
echo "Simulating high traffic..."
iperf3 -c localhost -t 20
