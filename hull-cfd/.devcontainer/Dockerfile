FROM opencfd/openfoam-default:2406
RUN export DEBIAN_FRONTEND=noninteractive && apt update -y && apt upgrade -y && apt install -y git
RUN cat /usr/lib/openfoam/openfoam2406/etc/bashrc >> ~/.bashrc