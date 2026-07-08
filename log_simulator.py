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
External_IPS = ['203.12.5.6', '192.168.1.101', '192.0.2.99', '185.220.101.5']

