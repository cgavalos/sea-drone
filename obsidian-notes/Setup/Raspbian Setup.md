
Install Raspbian 64-bit lite
Use raspberry pi imager for simpler setup
Passwords are in database
###### Set up Wireless AP

Plug in wireless dongle

Install needed packages:
* git
* haveged
* hostapd

Needed software:
* https://github.com/garywill/linux-router

Move the script to `/usr/local/bin` with `sudo mv ~/linux-router/lnxrouter /usr/local/bin/lnxrouter`

Add the line to the crontab with `sudo crontab -e`

```
@reboot /bin/sleep 60 ; /bin/bash -l /usr/local/bin/lnxrouter --ap wlan1 LongshotAP -p <password> --daemon > /tmp/lnxrouter.txt
```