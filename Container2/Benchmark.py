import os
import stat

def prepare_exp(SSHHost, SSHPort, REMOTEROOT, optpt):
    print("running benchmark.py. prepare_exp.......................................................")
   
    f = open("config", 'w')
    f.write("Host benchmark\n")
    f.write("   Hostname %s\n" % SSHHost)
    f.write("   Port %d\n" % SSHPort)
    f.close()
    

    f = open("run-experiment.sh", 'w')
    f.write("#!/bin/bash\n")
    f.write("set -x\n\n")
    
    #f.write("sshpass -p ubuntu ssh -t -F config benchmark \"/usr/local/bin/memcached -d -u ubuntu -p 11211 -P /tmp/memcached.pid\"\n")
    #f.write("sshpass -p ubuntu ssh -t -F config benchmark \"/usr/local/memcached/bin/memcached -d -u ubuntu -p 11211 -P /tmp/memcached.pid\"\n")
    #f.write("ssh -t -F config benchmark \"/usr/local/memcached/bin/memcached -d -u ubuntu -p 11211 -P /tmp/memcached.pid\"\n")

    #f.write("ssh -F config benchmark \"pidof memcached > memcached.pid\"\n")
    #f.write("ssh -oStrictHostKeyChecking=no -F config benchmark \"nohup memcached -p %d -d -P memcached.pid > memcached.out 2> memcached.err &\"\n" % REMOTEROOT) # adjust this line to properly start memcached
    #f.write("ssh -oStrictHostKeyChecking=no -F config benchmark \"nohup memcached -p %s -d -P memcached.pid > memcached.out 2> memcached.err &\"\n" % REMOTEROOT)
    #f.write("ssh -F config benchmark \"nohup memcached -u ubuntu -p 11211 -P memcached.pid > memcached.out 2> memcached.err &\"\n")
    
    # Start memcached process remotely on the server
    f.write("echo 'DEBUG: Starting memcached process...'\n")
    #f.write("ssh -F config benchmark \"nohup sudo -u ubuntu /usr/bin/memcached -p 11211 -d -P memcached.pid > memcached.out 2> memcached.err &\"\n")
    f.write("ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -F config benchmark \"nohup sudo -u ubuntu /usr/bin/memcached -p 11211 -d -P memcached.pid > memcached.out 2> memcached.err &\"\n")
    
    f.write("RESULT=`ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -F config benchmark \"pidof memcached\"`\n")
    f.write("echo 'DEBUG: memcached PID=' $RESULT\n")  # Print the PID of the memcached process
    f.write("ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -F config benchmark \"ps aux | grep memcached\"\n")  # Show memcached process info

    f.write("sleep 5\n")
    f.write("if [[ -z \"${RESULT// }\" ]]; then echo \"memcached process not running\"; CODE=1; else CODE=0; fi\n")
        
    f.write("echo 'DEBUG: Running mcperf...'\n")
    f.write("mcperf --linger=0 --conn-rate=%d --call-rate=%d --num-calls=%d --num-conns=%d --sizes=u1,16 --server=%s --port=11211 &> stats.log\n\n"
            % (int(optpt["connectionRate"]), int(optpt["callRate"]), int(optpt["noOfRequests"]), int(optpt["noOfConnections"]), SSHHost))
            
    f.write("echo 'DEBUG: Finished mcperf run. Checking logs...'\n")
    f.write("cat stats.log\n")        
    
    f.write("REQPERSEC=`grep \"Response rate\" stats.log | grep -Eo '[0-9]+([.][0-9]+)?' | head -1`\n")
    f.write("LATENCY=`grep \"Response time\" stats.log | grep -Eo '[0-9]+([.][0-9]+)?' | head -1`\n")
    
    f.write("echo \"requests latency\" > stats.csv\n")
    f.write("echo \"$REQPERSEC $LATENCY\" >> stats.csv\n")
    
    f.write("ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -F config benchmark \"sudo kill -9 $(cat memcached.pid)\"\n")
    f.write("scp -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -F config benchmark:~/memcached.* .\n")
    f.write("if [[ $(wc -l <stats.csv) -le 1 ]]; then CODE=1; fi\n\n")
    f.write("exit $CODE\n")

    f.close()
    os.chmod("run-experiment.sh", stat.S_IRWXU)
