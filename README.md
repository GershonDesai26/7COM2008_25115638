# 7COM2008 Coursework - Static Site

Static website for Task 3 of the 7COM2008 Wireless, Mobile and Cloud
Networking module. Deployed to **render.com** from this repository.

## Deployed URL

<https://sevencom2008-site.onrender.com>

## Repository contents

| File             | Purpose                                                       |
| ---------------- | ------------------------------------------------------------- |
| `index.html`     | Static web page served by render.com                          |
| `task1_wifi.py`  | Mininet-WiFi script (WPA2 WLAN with mobility, UDP transfer)   |
| `task2_sdn.py`   | Mininet + ONOS ring topology script (TCP transfer)            |
| `task3_cloud.py` | Mininet cloud-access topology (NAT to the Internet)           |
| `.gitignore`     | Ignores editor, cache and log files                           |

## Running the Mininet scripts

```bash
sudo mn -c
sudo python3 task1_wifi.py
sudo python3 task2_sdn.py   # requires ONOS running on 127.0.0.1:6653
sudo python3 task3_cloud.py # requires the static site deployed on render.com
```
