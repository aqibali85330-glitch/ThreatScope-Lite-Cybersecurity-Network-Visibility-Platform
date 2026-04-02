# 🌐 Network Threat Visibility Report

## 🚨 Suspicious Repeated Destinations
- 78.104.75.36 → 6184 packets | Risk Score: 5
- 172.64.155.209 → 813 packets | Risk Score: 5

## 📊 Top Protocols
- TCP: 4592
- TLSv1.3: 2702
- TLSv1.2: 1415
- QUIC: 355
- DNS: 276

## 🚪 Top Ports
- Port 443: 4563
- Port 80: 140
- Port 53: 43

## 🧠 Analyst Observation
High repeated TLS destinations may indicate CDN traffic, persistent browser sessions, or long-lived encrypted service communication. These IPs should be baselined across multiple captures.
