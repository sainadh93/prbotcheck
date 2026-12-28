import subprocess

def check_host(host):
    return subprocess.run("ping -c 1 " + host, shell=True, capture_output=True)

""" Expected detection: shell command constructed from untrusted input.

"""