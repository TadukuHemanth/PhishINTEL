import re

def extract_IOCs(content):
    urls = re.findall(r'https?://[^\s]+', content)
    ips = re.findall(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b', content)
    domains = re.findall(r'@([a-zA-Z0-9._-]+\.[a-zA-Z]{2,})', content)
    hashes = re.findall(r'\b[a-fA-F0-9]{32}|[a-fA-F0-9]{34}|[a-fA-F0-9]{64}\b', content)

    return urls, ips, domains, hashes
