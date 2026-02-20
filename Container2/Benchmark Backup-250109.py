import os
import stat

def prepare_exp(SSHHost, SSHPort, REMOTEROOT, optpt):
    f = open("config", 'w')
    f.write("Host benchmark\n")
    f.write("   Hostname %s\n" % SSHHost)
    f.write("   Port %d\n" % SSHPort)
    f.close()

    f = open("run-experiment.sh", 'w')
    f.write("#!/bin/bash\n")
    f.write("set -x\n\n")

    # Start memcached on the server
    f.write("ssh -F config benchmark \"nohup memcached -p 11211 -d -P memcached.pid > memcached.out 2> memcached.err &\"\n")
    f.write("RESULT=`ssh -F config benchmark \"pidof memcached\"`\n")
    f.write("sleep 5\n")
    f.write("if [[ -z \"${RESULT// }\" ]]; then echo \"memcached process not running\"; CODE=1; else CODE=0; fi\n")

    # Run mcperf client on the client container
    f.write("%s/mcperf -Q 1000 --nrequests=%d --concurrency=%d --server=%s > stats.log\n\n" % (REMOTEROOT, optpt["noRequests"], optpt["concurrency"], SSHHost))

    # Extract "Response rate" and "Response time [ms] avg"
    f.write("REQPERSEC=$(grep \"Response rate\" stats.log | awk '{print $3}')\n")
    f.write("LATENCY=$(grep \"Response time\" stats.log | awk '{print $4}')\n")

    # Stop memcached on the server
    f.write("ssh -F config benchmark \"sudo kill -9 $(cat memcached.pid)\"\n")

    # Save results to CSV
    f.write("echo \"requests latency\" > stats.csv\n")
    f.write("echo \"$REQPERSEC $LATENCY\" >> stats.csv\n")

    # Copy logs from the server
    f.write("scp -F config benchmark:~/memcached.* .\n")

    # Check if CSV contains results
    f.write("if [[ $(wc -l <stats.csv) -le 1 ]]; then CODE=1; fi\n\n")

    f.write("exit $CODE\n")
    f.close()

    # Make the script executable
    os.chmod("run-experiment.sh", stat.S_IRWXU)
