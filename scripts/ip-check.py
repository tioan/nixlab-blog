#!/usr/bin/env python3
"""Address and device-ID gate for the public version (called by build.sh).

Deny by default, exit 1 with file:line for anything not explicitly allowed,
so a new real value in a comment is caught here even before anonymize.sed
knows about it:

 - every IPv4/IPv6 address or network has to lie within ALLOWED: the
   example networks (RFC 5737, RFC 3849), loopback/wildcard and well-known
   public addresses the modules name on purpose;
 - every MAC address has to be a documentation or example value
   (MAC_ALLOWED);
 - every /dev/disk/by-id, by-uuid, by-partuuid name has to end in a
   placeholder such as <serial> - the real names carry the drive's serial
   number or the file system's UUID (nixlab#314).

For MACs and disk names the output names file, line and the kind of value,
never the value itself, so a failed run does not copy a serial number into
a terminal or a log.
"""
import ipaddress
import re
import sys

ALLOWED = [ipaddress.ip_network(n) for n in (
    # Example networks
    "192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24",  # RFC 5737
    "2001:db8::/32",                                       # RFC 3849
    "fd12:3456:789a::/48",  # the docs' ULA example (the homelab-inventory example, sites.ipv6Ula)
    # A host part behind a placeholder, "<ULA /64>::53": parsed as ::53, which
    # no real address is - ::/64 holds only loopback and unspecified.
    "::/64",
    # Loopback, wildcard, link-local
    "127.0.0.0/8", "0.0.0.0/32", "::1/128", "::/128", "fe80::/10",
    # Tailscale: CGNAT range, MagicDNS, ULA prefix - the same for every tailnet
    "100.64.0.0/10", "fd7a:115c:a1e0::/48",
    # Public DNS resolvers (modules/acme.nix, modules/networking.nix)
    "1.1.1.1/32", "1.0.0.1/32",
    "8.8.8.8/32",  # test target of the vendor DNS groups (docs reference/gruffi)
    "5.1.66.255/32", "185.150.99.255/32",  # dot.ffmuc.net
    "2001:678:e68:f000::/64", "2001:678:ed0:f000::/64",  # dot.ffmuc.net (v6)
    # QEMU user network guest default (agent VMs, modules/agent-vm-lab.nix)
    "10.0.2.15/32",
)]

# MAC addresses: the RFC 7042 documentation block 00-00-5E-00-53-xx, the
# made-up aa:bb:cc:... and the fixed example addresses of the inventory tests
# (tests/inventory.nix of the homelab-inventory input), which the schema page shows.
MAC_ALLOWED_PREFIXES = ("00:00:5e:00:53:", "aa:bb:cc:")
MAC_ALLOWED = {"52:54:00:12:34:56", "52:54:00:12:34:57", "52:54:00:00:00:99", "bc:24:11:aa:bb:cc"}
# Colon or hyphen separated, or the dotted xxxx.xxxx.xxxx form (Cisco).
MAC = re.compile(r"(?<![0-9A-Fa-f:.-])(?:(?:[0-9A-Fa-f]{2}([:-]))(?:[0-9A-Fa-f]{2}\1){4}[0-9A-Fa-f]{2}|(?:[0-9A-Fa-f]{4}\.){2}[0-9A-Fa-f]{4})(?![0-9A-Fa-f:.-])")

# Disk names: anything after by-id/, by-uuid/, by-partuuid/ that does not end
# in a <placeholder>. Covers ata-/nvme-/scsi-/usb-/wwn-/nvme-eui. names alike.
DISK = re.compile(r"by-(?:id|uuid|partuuid)/([^\s\"'`;,()\[\]]+)")
DISK_PLACEHOLDER = re.compile(r"<[a-z-]+>(?:-part\d+)?$")

V4 = re.compile(r"(?<![\w.])(\d{1,3}(?:\.\d{1,3}){3})(?:/(\d{1,2}))?(?![\w.])")
V6 = re.compile(r"(?<![\w:.])([0-9A-Fa-f]{0,4}(?::[0-9A-Fa-f]{0,4}){2,7})(?:/(\d{1,3}))?(?![\w:])")


def candidates(line):
    for rx in (V4, V6):
        for m in rx.finditer(line):
            addr, plen = m.group(1), m.group(2)
            try:
                net = ipaddress.ip_network(f"{addr}/{plen}" if plen else addr, strict=False)
            except ValueError:
                continue  # times like 04:00:00, version numbers etc.
            yield m.group(0), net


# Special-purpose blocks (RFC 6890) a module names as a whole, e.g. the reject
# set of the agent-test module (input nixos-agent-gate). Exact match only: a
# subnet or host inside them (192.168.192.0/24, 192.168.192.86) is a lab value and stays blocked.
SPECIAL_PURPOSE = [ipaddress.ip_network(n) for n in (
    "169.254.0.0/16", "172.16.0.0/12", "192.0.0.0/24", "192.168.0.0/16", "198.18.0.0/15",
)]


def allowed(net):
    if net in SPECIAL_PURPOSE:
        return True
    if net.prefixlen == 0:
        return True  # default routes 0.0.0.0/0 and ::/0
    if net.prefixlen <= 8:
        return True  # names a whole block ("in fd00::/8", "10.0.0.0/8"), not an address
    return any(net.version == a.version and net.subnet_of(a) for a in ALLOWED)


def mac_allowed(text):
    mac = text.lower().replace("-", ":")
    if "." in mac:  # dotted form -> colon notation
        mac = ":".join(g[i:i + 2] for g in mac.split(".") for i in (0, 2))
    return mac in MAC_ALLOWED or mac.startswith(MAC_ALLOWED_PREFIXES)


bad = 0
for path in sys.argv[1:]:
    with open(path, encoding="utf-8", errors="replace") as f:
        for no, line in enumerate(f, 1):
            for text, net in candidates(line):
                if not allowed(net):
                    print(f"{path}:{no}: {text}", file=sys.stderr)
                    bad += 1
            for m in MAC.finditer(line):
                if not mac_allowed(m.group(0)):
                    print(f"{path}:{no}: MAC address not on the allow list", file=sys.stderr)
                    bad += 1
            for m in DISK.finditer(line):
                if not DISK_PLACEHOLDER.search(m.group(1)):
                    print(f"{path}:{no}: disk name without a <placeholder> (serial number or UUID)", file=sys.stderr)
                    bad += 1
sys.exit(1 if bad else 0)
