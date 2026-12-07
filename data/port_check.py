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
def check_site(site, expected_ports, actual_ports):
    problems = []
    for port in expected_ports:
        want = expected_ports[port]["vlan"]
        got = actual_ports.get(port)
        if got is None:
            problems.append(f"{port}: expected VLAN{want}, found nothing")
        elif want != got:
            problems.append(f"{port}: expected {want}, found {got}")
    return problems
for site in ["DU001", "DU002", "DU003"]:
    problems = check_site(site, expected[site], actual[site])
    if problems:
        print(f"{site}: FAIL")
        for problem in problems:
            print(f"\t{problem}")
    else:
        print(f"{site}: PASS")


