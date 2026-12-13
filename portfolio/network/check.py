"""Validate the sample IPv4 plan offline. Optionally pass a different CSV path."""
import csv
import sys
from ipaddress import IPv4Network
from pathlib import Path

def validate(rows):
    sites, zones = {}, {}
    for row in rows:
        site, zone = row["site"], row["zone"]
        parent, net = map(IPv4Network, (row["summary"], row["subnet"]))
        if sites.setdefault(site, parent) != parent:
            raise ValueError(f"Inconsistent summary for {site}")
        if any(parent.overlaps(other) for name, other in sites.items() if name != site):
            raise ValueError(f"Overlapping site summary at {site}")
        if not net.subnet_of(parent) or net.prefixlen <= parent.prefixlen:
            raise ValueError(f"{net} must be a smaller subnet inside {parent}")
        if (site, zone) in zones or any(net.overlaps(n) for n in zones.values()):
            raise ValueError(f"Duplicate zone or overlapping subnet at {site}/{zone}")
        zones[site, zone] = net
    if not zones:
        raise ValueError("No allocations")
    return sites, zones

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("plan.csv")
    with path.open(newline="", encoding="utf-8") as source:
        sites, zones = validate(csv.DictReader(source))
    for (site, zone), net in zones.items():
        capacity = net.num_addresses - (2 if net.prefixlen < 31 else 0)
        print(site, zone, net, capacity, "usable addresses")
    print(f"PASS: {len(sites)} sites, {len(zones)} non-overlapping subnets")
