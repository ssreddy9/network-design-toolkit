expected = {
    "DU001": {"eth1/1": {"role": "PTP", "vlan": 100},
              "eth1/2": {"role": "ESXi", "vlan": 200}},
    "DU002": {"eth1/1": {"role": "PTP", "vlan": 100},
              "eth1/2": {"role": "ESXi", "vlan": 200}},
    "DU003": {"eth1/1": {"role": "PTP", "vlan": 100},
              "eth1/2": {"role": "ESXi", "vlan": 200}},
}
actual = {
    "DU001": {"eth1/1": 100, "eth1/2": 200},
    "DU002": {"eth1/1": 200, "eth1/2": 100},
    "DU003": {"eth1/1":100},
}
expected_ports = expected["DU001"]
actual_ports = actual["DU001"]
for port in expected_ports:
    print(port)
    print(actual_ports[port])
    print(expected_ports[port])

def check_site(site, expected_ports, actual_ports):
    problems = []
    for port in expected_ports:
        want = expected_ports[port]["vlan"]
        got = actual_ports[port]
        if want != got:
            problems.append(f"{port}: expected VLAN{want}, found{got}")
    return problems
for site in ["DU001", "DU002", "DU003"]:
    problems = check_site(site, expected[site], actual[site])
    if problems:
        print(f"{site}: FAIL")
        for problem in problems:
            print(f"\t{problem}")
    else:
        print(f"{site}: PASS")
print(check_site("DU001", expected["DU001"], actual["DU001"]))
print(check_site("DU002", expected["DU002"], actual["DU002"]))


