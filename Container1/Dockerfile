FROM ubuntu:16.04

# Container 1

MAINTAINER Md Ahsanul Bari <md_ahsanul.bari@mailbox.tu-dresden.de>

# Update package list and upgrade installed packages
RUN apt-get update
RUN apt-get upgrade -y

# Install necessary dependencies, including openssh-server and memcached
RUN apt-get install -y \
    build-essential \
    libevent-dev \
    openssh-server \
    wget \
    vim \
    sudo
	
RUN apt-get install -y memcached libmemcached-tools




# Create the ubuntu user with user ID 1000 and add it to sudoers
RUN useradd -rm -d /home/ubuntu --shell /bin/bash --groups sudo -u 1000 ubuntu
RUN echo 'root:bari' | chpasswd
RUN echo 'ubuntu:bari' | chpasswd

# Create necessary SSH directories and permissions
#RUN mkdir /var/run/sshd
#RUN mkdir -p /home/ubuntu/.ssh
# Set up SSH Directory and Authorized Keys
RUN mkdir -p /var/run/sshd /home/ubuntu/.ssh /etc/ssh && \
    chmod 700 /home/ubuntu/.ssh && \
    chown ubuntu:ubuntu /home/ubuntu/.ssh

# Generate SSH Host Keys (Only If Missing)
RUN ssh-keygen -A && \
    chmod 600 /etc/ssh/ssh_host_* && \
    chmod 644 /etc/ssh/ssh_host_*.pub && \
    chown root:root /etc/ssh/ssh_host_* /etc/ssh/ssh_host_*.pub

# Verify SSH Host Keys
RUN ls -l /etc/ssh/ssh_host_* || (echo "SSH keys not found!" && exit 1)


# Disable strict host key checking (optional but useful for automation)
RUN echo "StrictHostKeyChecking no" >> /etc/ssh/ssh_config

# Replace existing Port line or add if it doesn't exist (Newly added to remove port 22)
#RUN sed -i 's/^Port .*/Port 20022/' /etc/ssh/sshd_config || echo "Port 20022" >> /etc/ssh/sshd_config
RUN sed -i 's/^Port 22/Port 20022/' /etc/ssh/sshd_config || echo "Port 20022" >> /etc/ssh/sshd_config




# Copy SSH keys and set permissions
COPY id_rsa /home/ubuntu/.ssh/
COPY id_rsa.pub /home/ubuntu/.ssh/
COPY gitlab_id_rsa.pub /home/ubuntu/.ssh/
RUN cd /home/ubuntu/.ssh/ && cat id_rsa.pub >> authorized_keys && cat gitlab_id_rsa.pub >> authorized_keys
RUN chmod 700 /home/ubuntu/.ssh && chmod 600 /home/ubuntu/.ssh/* && chown -R ubuntu:ubuntu /home/ubuntu/.ssh

# Download, compile, and install memcached
RUN wget http://www.memcached.org/files/memcached-1.4.33.tar.gz && tar -zxf memcached-1.4.33.tar.gz && cd memcached-1.4.33 && ./configure --prefix=/usr/local/memcached && make && make test && make install

# Modify sshd_config to listen on all interfaces and allow key-based authentication
RUN sed -i 's/#ListenAddress 0.0.0.0/ListenAddress 0.0.0.0/' /etc/ssh/sshd_config && \
    sed -i 's/#PasswordAuthentication yes/PasswordAuthentication no/' /etc/ssh/sshd_config && \
    echo 'PermitRootLogin no' >> /etc/ssh/sshd_config && \
    echo 'PubkeyAuthentication yes' >> /etc/ssh/sshd_config
	
# Set SSH to listen on port 20022
#RUN sed -i 's/^Port 22/Port 20022/' /etc/ssh/sshd_config

#syntax validation
RUN sshd -t

# Expose the necessary ports for SSH (20022) and memcached (11211)
#changed from 22 to 20022
EXPOSE 20022 11211 

# Start the SSH service (commenting this command out so that my changes from 22 to 20022 works
#RUN service ssh start 

# Command to start SSH daemon
#CMD [ "/usr/sbin/sshd", "-D" ]

#trying to update the sshd_config file
CMD ["/bin/bash", "-c", "/usr/sbin/sshd -D -p 20022 & memcached -u ubuntu -p 11211"] 
#CMD ["/bin/bash", "-c", "/usr/sbin/sshd -D -f /etc/ssh/sshd_config & memcached -u ubuntu -p 11211"]


# Start memcached and SSH services automatically
#CMD service ssh start && nohup /usr/local/memcached/bin/memcached -p 11211 -u memcache -d && /usr/sbin/sshd -D

# Start SSH service and memcached automatically when the container starts
#CMD ["/bin/bash", "-c", "/usr/local/memcached/bin/memcached -p 11211 -d && /usr/sbin/sshd -D"]

