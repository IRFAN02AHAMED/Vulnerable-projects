import subprocess

import requests


def run_ping(host):
    return subprocess.check_output(f"ping -c 1 {host}", shell=True)


def fetch_url(url):
    return requests.get(url, verify=False, timeout=5).text
