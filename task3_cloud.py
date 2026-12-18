#!/usr/bin/python
"""
7COM2008 Wireless, Mobile and Cloud Networking - Task 3
Student ID: 25115638

Three-switch, two-host Mininet emulation that gives H1 access to the
public Internet through a NAT node, so that a static website hosted on
render.com (deployed from a GitHub repository) can be fetched from
inside H1's xterm.

    h1 -- s1 ---- s2 ---- s3 -- Internet
                   |
                  nat0 (10.0.0.254)
    h2 --/

Run with:
    sudo python3 task3_cloud.py
"""

from mininet.net     import Mininet
from mininet.node    import OVSController, OVSSwitch
from mininet.nodelib import NAT
from mininet.cli     import CLI
from mininet.log     import setLogLevel, info
from mininet.link    import TCLink


def cloud_topology():
    net = Mininet(controller=OVSController,
                  switch=OVSSwitch,
                  link=TCLink,
                  autoSetMacs=True)

    info("*** Adding default OpenFlow controller\n")
    c0 = net.addController('c0')

    info("*** Adding three OpenFlow switches\n")
    s1 = net.addSwitch('s1')
    s2 = net.addSwitch('s2')
    s3 = net.addSwitch('s3')

    info("*** Adding two hosts on 10.0.0.0/24\n")
    h1 = net.addHost('h1', ip='10.0.0.1/24', defaultRoute='via 10.0.0.254')
    h2 = net.addHost('h2', ip='10.0.0.2/24', defaultRoute='via 10.0.0.254')

    info("*** Adding NAT node for Internet access\n")
    nat0 = net.addHost('nat0',
                       cls=NAT,
                       ip='10.0.0.254/24',
                       subnet='10.0.0.0/24',
                       inNamespace=False)

    info("*** Wiring the topology\n")
    net.addLink(h1,  s1)
    net.addLink(h2,  s1)
    net.addLink(s1,  s2)
    net.addLink(s2,  s3)
    net.addLink(s2,  nat0)

    info("*** Starting network\n")
    net.build()
    c0.start()
    for sw in (s1, s2, s3):
        sw.start([c0])

    # Give H1 a working resolver
    h1.cmd('echo "nameserver 8.8.8.8" > /etc/resolv.conf')
    h2.cmd('echo "nameserver 8.8.8.8" > /etc/resolv.conf')

    info("*** Hints for the demo:\n"
         "    h1 ping -c 3 8.8.8.8\n"
         "    xterm h1\n"
         "    (in h1)  curl -I https://sevencom2008-site.onrender.com\n"
         "    (in h1)  lynx   https://sevencom2008-site.onrender.com\n")

    CLI(net)
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    cloud_topology()
