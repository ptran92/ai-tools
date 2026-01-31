My HOME topology:


Viettel router: 192.168.1.1
(SSID: VIETTEL / VIETTEL_5G)
<DHCP server: 192.168.1.1/24>
    (IP: 192.168.1.1)
            |
            |
            ETH 
            | 
            |
        192.168.1.2    
       Viettel Mesh1 
      (SSID: Viettel) 
<DHCP server: 192.168.100.1/24>
    (IP: 192.168.100.1)
            |-------------------------------|---------------------------|
            |                               |                           |
           ETH                             ETH                         ETH
            |                               |                           |
            |                               |                           |
Viettel Mesh2 (Viettel)         Viettel Mesh3 (Viettel)           Asus AP (SSID: ASUS/ASUS_5G)
       192.168.100.7                   192.168.100.5               192.168.100.22





Tests:

+++ With router VIETTEL_5G - DONE

3 times
    ↓ Download : 312.53 Mbps
    ↑ Upload   : 433.70 Mbps
    Ping       : 5.5 ms
    Jitter     : 0.8 ms
    ↓ Download : 318.41 Mbps
    ↑ Upload   : 465.59 Mbps
    Ping       : 6.2 ms
    Jitter     : 2.0 ms
    ↓ Download : 313.94 Mbps
    ↑ Upload   : 454.82 Mbps
    Ping       : 5.2 ms
    Jitter     : 0.2 ms
    

+++ With Viettel Mesh 1 - DONE

3 times
    ↓ Download : 291.74 Mbps
    ↑ Upload   : 383.72 Mbps
    Ping       : 5.9 ms
    Jitter     : 2.2 ms
    ↓ Download : 301.02 Mbps
    ↑ Upload   : 401.48 Mbps
    Ping       : 5.8 ms
    Jitter     : 0.4 ms
    ↓ Download : 299.15 Mbps
    ↑ Upload   : 454.64 Mbps
    Ping       : 5.5 ms
    Jitter     : 0.9 ms



+++ With ASUS 5G old setup  - DONE
3 times
    ↓ Download : 64.73 Mbps
    ↑ Upload   : 93.65 Mbps
    Ping       : 6.8 ms
    Jitter     : 33.3 ms
    ↓ Download : 85.39 Mbps
    ↑ Upload   : 93.58 Mbps
    Ping       : 6.8 ms
    Jitter     : 0.5 ms
    ↓ Download : 83.38 Mbps
    ↑ Upload   : 93.77 Mbps
    Ping       : 6.3 ms
    Jitter     : 0.9 ms



+++ With Mikrotik - DONE

3 times
    ↓ Download : 327.83 Mbps
    ↑ Upload   : 485.42 Mbps
    Ping       : 5.6 ms
    Jitter     : 0.8 ms
    ↓ Download : 380.20 Mbps
    ↑ Upload   : 580.65 Mbps
    Ping       : 5.5 ms
    Jitter     : 0.6 ms
    ↓ Download : 375.66 Mbps
    ↑ Upload   : 503.82 Mbps
    Ping       : 5.4 ms
    Jitter     : 1.1 ms

--------------------------------------------------------------------------------

+++ With ASUS 5G <--- Mikrotik <---- Viettel Router DONE
3 times
    ↓ Download : 91.60 Mbps
    ↑ Upload   : 93.83 Mbps
    Ping       : 5.1 ms
    Jitter     : 0.2 ms
    ↓ Download : 94.09 Mbps
    ↑ Upload   : 93.93 Mbps
    Ping       : 6.5 ms
    Jitter     : 0.9 ms
    ↓ Download : 91.99 Mbps
    ↑ Upload   : 93.96 Mbps
    Ping       : 6.0 ms
    Jitter     : 0.4 ms

+++ With Mikrotik on 1st floor (with ASUS 5G <--- Mikrotik <---- Viettel Router) - DONE
3 times
    ↓ Download : 304.29 Mbps
    ↑ Upload   : 320.35 Mbps
    Ping       : 5.0 ms
    Jitter     : 1.0 ms
    ↓ Download : 338.75 Mbps
    ↑ Upload   : 362.65 Mbps
    Ping       : 5.4 ms
    Jitter     : 1.6 ms
    ↓ Download : 305.84 Mbps
    ↑ Upload   : 367.81 Mbps
    Ping       : 5.7 ms
    Jitter     : 0.5 ms


+++ Mikrotik as ASUS -- DONE
3 times
    ↓ Download : 70.78 Mbps
    ↑ Upload   : 69.82 Mbps
    Ping       : 5.2 ms
    Jitter     : 0.3 ms
    ↓ Download : 93.07 Mbps
    ↑ Upload   : 94.00 Mbps
    Ping       : 6.1 ms
    Jitter     : 0.6 ms
    ↓ Download : 93.45 Mbps
    ↑ Upload   : 93.98 Mbps
    Ping       : 5.7 ms
    Jitter     : 1.3 ms


+++ Mikrotik same level as ASUS in old setup level 2nd
3 times
    ↓ Download : 84.68 Mbps
    ↑ Upload   : 93.65 Mbps
    Ping       : 6.5 ms
    Jitter     : 68.5 ms
    ↓ Download : 89.78 Mbps
    ↑ Upload   : 93.28 Mbps
    Ping       : 5.8 ms
    Jitter     : 1.0 ms
    ↓ Download : 86.78 Mbps
    ↑ Upload   : 93.17 Mbps
    Ping       : 5.3 ms
    Jitter     : 0.4 ms


+++ Mikrotik <---- Router, placed next to ASUS
3 times
    ↓ Download : 92.44 Mbps
    ↑ Upload   : 92.68 Mbps
    Ping       : 5.7 ms
    Jitter     : 0.3 ms
    ↓ Download : 92.64 Mbps
    ↑ Upload   : 92.70 Mbps
    Ping       : 6.1 ms
    Jitter     : 0.8 ms
    ↓ Download : 90.80 Mbps
    ↑ Upload   : 92.68 Mbps
    Ping       : 5.1 ms
    Jitter     : 0.5 ms



-> Ethernet cable within the building connecting router --> wifi modems is very BAD
Same setup with mikrotik -> router, but the speed is so different when moving level 2nd, placed next to ASUS


-> After replacing the cables

Mikrotik (2nd floor) <---- router:

    ↓ Download : 375.72 Mbps
    ↑ Upload   : 479.82 Mbps
    Ping       : 7.6 ms
    Jitter     : 29.8 ms
    ↓ Download : 337.65 Mbps
    ↑ Upload   : 505.17 Mbps
    Ping       : 5.7 ms
    Jitter     : 0.8 ms
    ↓ Download : 399.36 Mbps
    ↑ Upload   : 469.38 Mbps
    Ping       : 4.7 ms
    Jitter     : 0.6 ms


ASUS (2nd floor) <--- Mikrotik <----- router:
    ↓ Download : 272.09 Mbps
    ↑ Upload   : 705.91 Mbps
    Ping       : 7.4 ms
    Jitter     : 5.4 ms
    ↓ Download : 309.66 Mbps
    ↑ Upload   : 681.31 Mbps
    Ping       : 5.9 ms
    Jitter     : 0.7 ms
    ↓ Download : 305.02 Mbps
    ↑ Upload   : 694.15 Mbps
    Ping       : 5.4 ms
    Jitter     : 2.7 ms



----- FINAL ------

At Viettel router (last week)
    ↓ Download : 312.53 Mbps
    ↑ Upload   : 433.70 Mbps
    Ping       : 5.5 ms
    Jitter     : 0.8 ms
    ↓ Download : 318.41 Mbps
    ↑ Upload   : 465.59 Mbps
    Ping       : 6.2 ms
    Jitter     : 2.0 ms
    ↓ Download : 313.94 Mbps
    ↑ Upload   : 454.82 Mbps
    Ping       : 5.2 ms
    Jitter     : 0.2 ms

------->
ASUS_5G

+++++ BEFORE 
3 times
    ↓ Download : 64.73 Mbps
    ↑ Upload   : 93.65 Mbps
    Ping       : 6.8 ms
    Jitter     : 33.3 ms
    ↓ Download : 85.39 Mbps
    ↑ Upload   : 93.58 Mbps
    Ping       : 6.8 ms
    Jitter     : 0.5 ms
    ↓ Download : 83.38 Mbps
    ↑ Upload   : 93.77 Mbps
    Ping       : 6.3 ms
    Jitter     : 0.9 ms

+++++ AFTER
    ↓ Download : 257.92 Mbps
    ↑ Upload   : 693.65 Mbps
    Ping       : 6.5 ms
    Jitter     : 14.5 ms
    ↓ Download : 236.06 Mbps
    ↑ Upload   : 719.24 Mbps
    Ping       : 6.6 ms
    Jitter     : 68.9 ms
    ↓ Download : 307.42 Mbps
    ↑ Upload   : 718.21 Mbps
    Ping       : 5.7 ms
    Jitter     : 0.9 ms
------->
Mikrotik_5G

+++++ BEFORE 
    ↓ Download : 327.83 Mbps
    ↑ Upload   : 485.42 Mbps
    Ping       : 5.6 ms
    Jitter     : 0.8 ms
    ↓ Download : 380.20 Mbps
    ↑ Upload   : 580.65 Mbps
    Ping       : 5.5 ms
    Jitter     : 0.6 ms
    ↓ Download : 375.66 Mbps
    ↑ Upload   : 503.82 Mbps
    Ping       : 5.4 ms
    Jitter     : 1.1 ms


+++++ AFTER


