import random
import time
from datetime import datetime

# Legitimate users who generate normal traffic
legitimate_users = ['alice', 'bob', 'charlie', 'dave', 'eve']
# Common usernames that might be used in brute force attacks
common_usernames = ['admin', 'root', 'test', 'guest', 'user', 'postgre', 'oracle']
# Internal, trusted IP addresses. Not blocked
Internal_IPs = ['10.0.1.30', '10.0.1.31', '10.0.1.32', '10.0.1.33']
# External, untrusted IP addresses to simulate attackers. Blocked
External_IPs = ['203.12.5.6', '192.168.1.101', '192.0.2.99', '185.220.101.5']

def generate_normal_event():
    event_types = [('ssh_success', 'Accepted publickey for {user} from {ip} on port 22'), 
                   ('sudo_command', '{user} : TTY=pts/o ; PWD=/home/{user} ; COMMAND=/bin/ls'),
                   ('file_access', '{user} accessed file /var/log/syslog from {ip}')]
    
    event_type, frame = random.choice(event_types)
    user = random.choice(legitimate_users)
    ip = random.choice(Internal_IPs)
    # Return a formatted log entry
    return {'timestamp': datetime.now().isoformat(),
            'event_type': event_type,
            'username': user,
            'source_ip': ip,
            'message': frame.format(user=user, ip=ip) 
            }

def generate_brute_force_event(count = 8):
    user = random.choice(common_usernames)
    ip = random.choice(External_IPs)
    events = []
    for i in range(count):
        events.apped({'timestamp': datetime.now().isoformat(),
                      'event_type': 'ssh_failed',
                      'username': user,
                      'source_ip': ip,
                      'message': f'failed password for {user} from {ip} on port 22 ssh2'})
        # simulate small delay in between attempts
        time.sleep(0.1)

    return events

def generate_port_scan_event(count = 6):
    # Generate port scanning events from one source ip
    ip = random.choice(External_IPs)
    events = []
    ports = random.sample(range(0, 65535), count)
    # for port in ports:
        # continue with generating "count" port scan events

