Computer Networks was one of the weakest areas in 2026, with a national average of about 39 per cent when it was grouped with cloud computing. Many of the questions are short calculations with small numbers. No calculator is allowed, so practise the arithmetic by hand.

## Units first

File sizes are normally in **bytes** and link speeds in **bits** per second. The 2027 paper states its assumptions: 1 MB is 10⁶ bytes and 1 Mbps is 10⁶ bits per second.

**Worked example.** How long does a 45 MB file take over a 10 Mbps link, ignoring delay and overhead? 45 MB × 8 = 360 megabits. 360 ÷ 10 = 36 seconds. The tempting wrong answer is 4.5 seconds, from forgetting the factor of 8.

## Subnetting without fear

Use the **block size** method. For the octet where the mask changes, block size = 256 - mask value.

**Worked example.** Which network does `192.168.10.77/27` belong to?

1. /27 means the last octet has 3 network bits: 11100000 = 224.
2. Block size = 256 - 224 = 32. Networks start at 0, 32, 64, 96 and so on.
3. 77 lies between 64 and 95. The network is `192.168.10.64` and the broadcast address is `192.168.10.95`.
4. Usable hosts: .65 to .94, which is 2⁵ - 2 = 30.

| Prefix | Mask (last octet) | Block | Usable hosts |
|---|---|---|---|
| /25 | 128 | 128 | 126 |
| /26 | 192 | 64 | 62 |
| /27 | 224 | 32 | 30 |
| /28 | 240 | 16 | 14 |
| /29 | 248 | 8 | 6 |
| /30 | 252 | 4 | 2 |

To choose a subnet for a lab of 50 computers, take the smallest block that fits: /26, with 62 usable addresses. A /27 has only 30.

## How a router chooses

A router uses the **most specific** matching route, called longest prefix match. Given routes for `10.0.0.0/8`, `10.1.0.0/16`, `10.1.2.0/24` and a default, a packet for `10.1.3.9` matches the first two and the default. The /16 is the longest match, so it wins. The /24 does not match, because the third octet is 3 and not 2.

## What each layer adds

| Layer | Unit | Address | Device or protocol |
|---|---|---|---|
| Application | Message | Name, URL | HTTP, DNS, SMTP |
| Transport | Segment | Port | TCP, UDP |
| Network | Packet | IP address | Router |
| Data link | Frame | MAC address | Switch |
| Physical | Bits | none | Cable, radio |

As a packet crosses several routers, its source and destination **IP** addresses normally stay the same (network address translation is the exception), while the **MAC** addresses change on every hop.

## TCP throughput and the window

TCP can send only one window of unacknowledged data per round trip. So:

`maximum throughput ≈ window size ÷ round-trip time`

**Worked example.** Window 64,000 bytes, round-trip time 100 ms. 64,000 × 8 = 512,000 bits every 0.1 s, or 5.12 Mbps. Upgrading the link from 50 to 100 Mbps changes nothing, because the window is the limit. This is a favourite pattern for Analyze questions.

Keep two mechanisms apart. **Flow control** protects a slow *receiver* and uses the advertised window. **Congestion control** protects the *network* and reduces the sending rate when loss or delay suggests congestion.

## TCP or UDP

Choose TCP when every byte matters: web pages, email, file transfer. Choose UDP when late data is useless: live voice, video calls, online games. A lost 20 ms of speech is better skipped than replayed late. Saying "UDP is faster" is only part of the reason. The deeper reason is that retransmission does not help.

## Troubleshoot by layer

A user can open a site by its IP address but not by its name. The physical, network and transport layers are clearly working, so the fault is in name resolution: check **DNS**. If neither works but the gateway answers a ping, look beyond the gateway. If the gateway does not answer either, check the address, mask and cable or Wi-Fi.

## Mistakes that cost marks

- Forgetting to subtract the network and broadcast addresses when counting hosts.
- Mixing up a hub, which repeats to all ports, a switch, which forwards by MAC, and a router, which forwards by IP.
- Treating `172.32.0.1` as private. The private range is 172.16.0.0 to 172.31.255.255.
- Quoting 32-bit addresses for IPv6. They are 128 bits.

## How to revise it

Do five subnetting problems a day for a week, timing yourself. Aim for under 90 seconds each. Then follow one web request from typing the address to seeing the page, naming the protocol at each step: DHCP, ARP, DNS, TCP, TLS, HTTP.
