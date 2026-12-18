#!/usr/bin/python
"""
7COM2008 Wireless, Mobile and Cloud Networking - Task 2
Student ID: 25115638
TCP Server: Server 1 (srv1)
TCP Client: H5
TCP Port:   1120

Ring-topology Software-Defined Network under an external ONOS controller.
Six lecture rooms (A - F) each contain one OpenFlow switch and one host;
the server room contains two OpenFlow switches and two servers. Eight
switches are joined in a closed ring:

    s1 - s2 - s3 - s4 - s5 - s6 - s7 - s8 - s1

Hosts and servers share the Class B private range 172.16.0.0/16.

Run with:
    sudo python3 task2_sdn.py
"""

from mininet.net   import Mininet
from mininet.node  import RemoteController, OVSSwitch
from mininet.cli   import CLI
from mininet.log   import setLogLevel, info
from mininet.link  import TCLink

STUDENT_ID = "25115638"
TCP_PORT   = 1120


def ring_topology():
    net = Mininet(controller=RemoteController,
                  switch=OVSSwitch,
                  link=TCLink,
                  autoSetMacs=False)

    info("*** Adding ONOS remote controller on 127.0.0.1:6653\n")
    c0 = net.addController('c0',
                           controller=RemoteController,
                           ip='127.0.0.1',
                           port=6653)

    info("*** Adding switches (one per lecture room + two in server room)\n")
    switches = []
    for i in range(1, 9):   # s1 .. s8
        sw = net.addSwitch('s%d' % i, protocols='OpenFlow13')
        switches.append(sw)

    # Convenience names
    s1, s2, s3, s4, s5, s6, s7, s8 = switches

    info("*** Adding hosts on 172.16.0.0/16\n")
    h1 = net.addHost('h1', ip='172.16.0.1/16',  mac='00:00:00:00:00:01')
    h2 = net.addHost('h2', ip='172.16.0.2/16',  mac='00:00:00:00:00:02')
    h3 = net.addHost('h3', ip='172.16.0.3/16',  mac='00:00:00:00:00:03')
    h4 = net.addHost('h4', ip='172.16.0.4/16',  mac='00:00:00:00:00:04')
    h5 = net.addHost('h5', ip='172.16.0.5/16',  mac='00:00:00:00:00:05')
    h6 = net.addHost('h6', ip='172.16.0.6/16',  mac='00:00:00:00:00:06')

    info("*** Adding servers\n")
    srv1 = net.addHost('srv1', ip='172.16.0.101/16', mac='00:00:00:00:01:01')
    srv2 = net.addHost('srv2', ip='172.16.0.102/16', mac='00:00:00:00:01:02')

    info("*** Wiring hosts to their room switches\n")
    net.addLink(h1, s1)   # Lecture Room A
    net.addLink(h2, s2)   # Lecture Room B
    net.addLink(h3, s3)   # Lecture Room C
    net.addLink(h4, s4)   # Lecture Room D
    net.addLink(h5, s5)   # Lecture Room E
    net.addLink(h6, s6)   # Lecture Room F
    net.addLink(srv1, s7) # Server Room (switch 1)
    net.addLink(srv2, s8) # Server Room (switch 2)

    info("*** Closing the ring between switches\n")
    for i in range(8):
        net.addLink(switches[i], switches[(i + 1) % 8])

    info("*** Starting network\n")
    net.build()
    c0.start()
    for sw in switches:
        sw.start([c0])

    info("*** Hints for the demo:\n"
         "    pingall                                # verify ring connectivity\n"
         "    xterm srv1 h5                          # open two xterms\n"
         "    (on srv1) iperf -s -p 1120 -i 1\n"
         "    (on h5)   iperf -c 172.16.0.101 -t 120 -p 1120\n")

    CLI(net)
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    ring_topology()
