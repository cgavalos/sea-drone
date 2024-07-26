
Install Raspbian 64-bit lite
Use raspberry pi imager for simpler setup
Passwords are in database

Needed packages:
* podman?
* haveged
* hostapd
* vim

Needed software:
* https://github.com/garywill/linux-router

Add the line to the crontab with `sudo crontab -e`

```
@reboot /bin/sleep 60 ; /bin/bash -l /usr/local/bin/lnxrouter --ap wlan1 LongshotAP -p <password> --daemon > /tmp/lnxrouter.txt
```