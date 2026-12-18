#!/usr/bin/python
"""
7COM2008 Wireless, Mobile and Cloud Networking - Task 1
Student ID: 25115638
UDP Port: 5576

Mininet-WiFi emulation of a WiFi network with:
  - 2 Access Points (DI524, WPA2, failMode=standalone)
  - 2 Stations (Class C private IPs) with mobility
  - Linear physical link between APs
  - Mobility of STA1 between 10 s and 20 s (min_v=1, max_v=5)
  - UDP transfer of 120 s at 10 Mbps on port 5576

Run with:
    sudo python3 task1_wifi.py
"""

from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.link import wmediumd
from mn_wifi.wmediumdConnector import interference

STUDENT_ID = "25115638"
UDP_PORT   = 5576


def topology():
    """Build the WiFi topology and run the experiment."""
    net = Mininet_wifi(controller=None,
                       accessPoint=OVSKernelAP,
                       link=wmediumd,
                       wmediumd_mode=interference)

    info("*** Creating nodes\n")
    # Access points - DI524 model, WPA2, failMode=standalone, PSK = student ID
    ap1 = net.addAccessPoint('ap1',
                             ssid='ap1-ssid',
                             mode='g',
                             channel='1',
                             passwd=STUDENT_ID,
                             encrypt='wpa2',
                             failMode='standalone',
                             model='DI524',
                             mac='00:00:00:00:0A:01',
                             position='30,40,0',
                             range=35)

    ap2 = net.addAccessPoint('ap2',
                             ssid='ap2-ssid',
                             mode='g',
                             channel='6',
                             passwd=STUDENT_ID,
                             encrypt='wpa2',
                             failMode='standalone',
                             model='DI524',
                             mac='00:00:00:00:0A:02',
                             position='90,40,0',
                             range=35)

    # Stations - Class C private IPs, locally-administered MACs
    sta1 = net.addStation('sta1',
                          ip='192.168.0.11/24',
                          mac='00:00:00:00:00:11',
                          passwd=STUDENT_ID,
                          encrypt='wpa2',
                          position='25,40,0')

    udp  = net.addStation('udp',
                          ip='192.168.0.12/24',
                          mac='00:00:00:00:00:12',
                          passwd=STUDENT_ID,
                          encrypt='wpa2',
                          position='95,40,0')

    info("*** Configuring propagation model\n")
    net.setPropagationModel(model="logDistance", exp=4)

    info("*** Configuring Wi-Fi nodes\n")
    net.configureWifiNodes()

    # Physical (wired) link between the two access points - linear topology
    info("*** Adding wired link between ap1 and ap2\n")
    net.addLink(ap1, ap2)

    # Mobility: STA1 roams from AP1's cell to AP2's cell between t=10s and t=20s
    info("*** Adding mobility to sta1\n")
    net.startMobility(time=0, mob_rep=1, reverse=False)
    net.mobility(sta1, 'start', time=10, position='25,40,0')
    net.mobility(sta1, 'stop',  time=20, position='95,40,0')
    net.stopMobility(time=25)

    net.setMobilityModel(time=0,
                         model='RandomDirection',
                         max_x=150,
                         max_y=80,
                         min_v=1,
                         max_v=5,
                         seed=20)

    info("*** Starting network\n")
    net.build()
    ap1.start([])
    ap2.start([])

    info("*** Running CLI\n")
    info("*** Hints for the demo:\n"
         "    sta1 iw dev sta1-wlan0 link       # show associated AP\n"
         "    sta1 ping -c 4 192.168.0.12       # ping the UDP station\n"
         "    xterm udp sta1                    # open xterms for iperf\n"
         "    (on udp)  iperf -s -u -p 5576 -i 1\n"
         "    (on sta1) iperf -c 192.168.0.12 -u -b 10M -t 120 -p 5576\n")
    CLI(net)

    info("*** Stopping network\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
