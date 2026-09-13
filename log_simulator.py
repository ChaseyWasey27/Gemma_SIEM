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
    user = random.choice(legitimate_users)
    ip = random.choice(Internal_IPs)
    event_types = [('ssh_success', f'Accepted publickey for {user} from {ip} on port 22'), 
                   ('sudo_command', f'{user} : TTY=pts/o ; PWD=/home/{user} ; COMMAND=/bin/ls'),
                   ('file_access', f'{user} accessed file /var/log/syslog from {ip}')]
    event_type, frame = random.choice(event_types)
    # Return a formatted log entry
    return {'timestamp': datetime.now().isoformat(),
            'event_type': event_type,
            'username': user,
            'source_ip': ip,
            'message': frame.format(user=user, ip=ip) 
            }

def generate_brute_force_events(count = 8):
    user = random.choice(common_usernames)
    ip = random.choice(External_IPs)
    events = []
    for i in range(count):
        events.append({'timestamp': datetime.now().isoformat(),
                      'event_type': 'ssh_failed',
                      'username': user,
                      'source_ip': ip,
                      'message': f'failed password for {user} from {ip} on port 22 ssh2',
                      })
        # simulate small delay in between attempts
        time.sleep(0.1)

    return events

def generate_port_scan_event(count = 6):
    # Generate port scanning events from one source ip
    ip = random.choice(External_IPs)
    events = []
    # Realistic targets
    protocols = ['TCP', 'UDP']
    common_tcp_ports = [7, 21, 22, 23, 25, 53, 80, 88, 110, 143, 443, 445, 465, 3389, 8080]
    common_udp_ports = [7, 23, 53, 67, 88, 110, 443, 445, 500, 514, 587]

    selected_protocol = random.choice(protocols)
    # Realistic port list based on protocol
    if selected_protocol == 'TCP':
        scanned_ports = random.sample(common_tcp_ports, random(4,6))
        while len(scanned_ports) < count:
            random_ports = random.sample(1024, 65535)
            if random_ports not in scanned_ports:
                scanned_ports+=random_ports
            else:
                scanned_ports.append(random.choice(1024,65535))
    # UDP traffic
    else:
        scanned_ports = random.sample(common_udp_ports, count)

    # Generate event logs
    for port in scanned_ports:
        events.append({'timestamp': datetime.now().isoformat(),
                       'event_type': 'port_scan',
                       'source_ip': ip,
                       'username': common_usernames,
                       'message': f'Attempted Connection from {ip} to {selected_protocol} port {port} (status: CLOSED)',
                       })
    return events

def generate_privilege_escalation_event():
    # Failed then succesful logins and access to sudo command
    ip = random.choice(External_IPs)
    user = random.choice(common_usernames)
    events = []
    # inital bruteforce attempts
    for i in range(5):
        events.append({
            'timestamp': datetime.now().isoformat(),
            'source_ip': ip,
            'event_type': 'failed_ssh_login',
            'username': user,
            'message': f'Failed password for {user} from {ip} port 22 ssh2'
        })
    # succesful breach
    events.append({
        'timestamp': datetime.now().isoformat(),
        'source_ip': ip,
        'event_type': 'succesful_ssh_login',
        'username': user,
        'message': f'Succesful login for {user} from {ip} port 22 ssh2'
    })
    # Privilege escalation to root
    events.append({
        'timestamp': datetime.now().isoformat(),
        "source_ip": ip,
        "event_type": "sudo_command",
        "username": user,
        "message": f"{user} : TTY=pts/1 ; PWD=/root ; COMMAND=/bin/bash"
    })
    return events

def event_stream(attack_probability=0.3):
    # Mix normal and malicious events
    while True:
        if random.random() < attack_probability:
            # malicious event
            attack = random.choice([generate_brute_force_events, generate_port_scan_event, generate_privilege_escalation_event])
            for event in attack():
                yield event
                time.sleep(random.uniform(0.1, 0.))
        else:
            # normal event
            yield generate_normal_event()
            time.sleep(random.uniform(0.2, 0.5))



