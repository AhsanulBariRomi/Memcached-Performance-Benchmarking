FROM ubuntu:16.04

# Container 2

MAINTAINER Md Ahsanul Bari <md_ahsanul.bari@mailbox.tu-dresden.de>

# Update package list and upgrade installed packages
RUN apt-get update
RUN apt-get upgrade -y

# Install necessary dependencies and configure SSH
RUN apt install -y openssh-server
RUN apt -y install python
RUN apt-get install build-essential openssh-server libevent-dev sudo -y
RUN apt-get install memcached libmemcached-tools -y

RUN apt-get update && apt-get install -y sshpass



# Ensure SSH listens only on Port 10022 (Newly added to remove port 22"
#RUN sed -i '/^Port /d' /etc/ssh/sshd_config && \
    #echo "Port 10022" >> /etc/ssh/sshd_config

# Install unzip and required utilities
RUN apt-get install -y unzip git autoconf python3-pip

# Install Dude package
RUN wget https://bitbucket.org/db7/dude/get/fea6e9012597.zip
RUN mkdir dude && unzip fea6e9012597.zip -d dude/
RUN cd dude/db7-dude-fea6e9012597/ && python setup.py install

# Install mcperf dependencies
RUN apt-get install -y wget build-essential

# Run mcperf installation steps
RUN wget -O mcperf.tar.gz https://storage.googleapis.com/google-code-archive-downloads/v2/code.google.com/twemperf/mcperf-0.1.1.tar.gz
RUN mkdir mcperf && tar -xvf mcperf.tar.gz --strip-components=1 -C ./mcperf/
RUN cd /mcperf && ./configure && make && sudo make install

# Install R base separately (to avoid issues with R installation)
RUN apt-get install -y r-base

# Debugging step: Check if R is installed and print version
RUN which R || echo "R not installed"
RUN R --version || echo "R command failed"

# Install R lattice library for plotting
RUN R -e "install.packages('lattice', repos='http://cran.rstudio.com/')"

# Create a non-root user `ubuntu` with UID 1000
RUN useradd -rm -d /home/ubuntu --shell /bin/bash --groups sudo -u 1000 ubuntu
RUN echo 'root:bari' | chpasswd
RUN echo 'ubuntu:bari' | chpasswd

# Copy SSH keys and configure SSH
COPY id_rsa /home/ubuntu/.ssh/
COPY id_rsa.pub /home/ubuntu/.ssh/
COPY gitlab_id_rsa.pub /home/ubuntu/.ssh/
RUN cd /home/ubuntu/.ssh/ && cat id_rsa.pub >> authorized_keys && cat gitlab_id_rsa.pub >> authorized_keys

#Ensure SSH Daemon Starts
#newly added
#RUN mkdir -p /etc/ssh
#RUN mkdir -p /var/run/sshd && chmod 0755 /var/run/sshd
#SSH Setup (changed the ssh-keygen -A to use the volume part and old version)
RUN mkdir -p /etc/ssh /var/run/sshd && \
    if [ -z "$(ls -A /etc/ssh/ssh_host_* 2>/dev/null)" ]; then \
        echo "Generating missing SSH keys..."; \
        ssh-keygen -A; \
    fi && \
    chmod 600 /etc/ssh/ssh_host_* && chmod 644 /etc/ssh/ssh_host_*.pub && \
    chown root:root /etc/ssh/ssh_host_*


# Copy required project files
COPY Benchmark.py /home/ubuntu
COPY Dudefile /home/ubuntu
COPY graphs.R /home/ubuntu
COPY run.sh /home/ubuntu

#permission to make changes in the sshd_config

# Ensure correct permissions for the run.sh script
RUN chmod 777 /home/ubuntu/run.sh

# Add SSH configuration to disable host key checking
RUN mkdir -p /root/.ssh && echo "Host *\n  StrictHostKeyChecking no\n  UserKnownHostsFile /dev/null" > /root/.ssh/config

# Set SSH to listen on port 10022
#RUN sed -i 's/^Port 22/Port 10022/' /etc/ssh/sshd_config
#sed -i 's/^Port 22/Port 10022/' /etc/ssh/sshd_config || echo "Port 10022"
RUN sed -i 's/^Port 22/Port 10022/' /etc/ssh/sshd_config || echo "Port 10022" >> /etc/ssh/sshd_config


#syntax validation
RUN sshd -t


# Work directory for user ubuntu
WORKDIR /home/ubuntu/
RUN sed -i -e 's/\r$//' run.sh

# Expose SSH (10022) and memcached (11211) ports
#changed from 22 to 10022
EXPOSE 10022 11211 

# Start SSH service (changing the port 22 to 10022)
#RUN service ssh start  


# Command to start the SSH server
CMD ["/usr/sbin/sshd", "-D"]
#CMD ["/usr/sbin/sshd", "-D", "-f", "/etc/ssh/sshd_config"]
