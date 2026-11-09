# Coses a afegir a l'escàner

## Tècniques d'escaneig
- [ ] SYN scan (`-sS`): raw sockets, cal root/CAP_NET_RAW. Més ràpid i semi-sigilós que connect scan.
- [ ] UDP scan: més complicat (sense handshake, cal interpretar absència de resposta o ICMP port-unreachable).
- [ ] FIN / XMAS / NULL scan: variants per intentar esquivar firewalls senzills.
- [ ] Detecció `open` vs `closed` vs `filtered` (ara mateix només distingeixo open/no-open).
- [ ] Ordre de ports aleatori (menys patró detectable).
- [ ] Control de velocitat/rate limiting (no saturar la xarxa ni saltar IDS).
- [ ] Suport IPv6.

## Detecció de serveis i versions
- [ ] Banner actiu: per serveis que no parlen primer (HTTP, HTTPS...) cal enviar una petició (`HEAD / HTTP/1.0`) abans d'esperar resposta.
- [ ] Handshake TLS per treure info del certificat (CN, issuer, data de caducitat, versions TLS suportades).
- [ ] Taula de firmes (regex) per identificar servei+versió a partir del banner, a l'estil `nmap-service-probes`.
- [ ] Fingerprint de sistema operatiu bàsic (TTL, window size del SYN-ACK) — aproximat, no tan fiable com el d'nmap.

## Correlació amb vulnerabilitats
- [ ] Consulta a l'API de NVD (CVE) a partir de servei+versió detectats.
- [ ] Alternativa offline: base de dades local de `searchsploit` (Exploit-DB).
- [ ] Checks específics "coneguts" un cop identificat el servei:
  - TLS: versions antigues (SSLv3/TLS1.0), cifrats febles, cert caducat/autosignat.
  - HTTP: capçaleres de seguretat absents (HSTS, CSP, X-Frame-Options).
  - SSH: algorismes d'autenticació/xifrat obsolets.
  - FTP: login anònim permès.
- [ ] Sistema de "plugins" per afegir checks nous sense tocar el core (a l'estil NSE scripts d'nmap).

## Rendiment
- [ ] Passar de threads a `asyncio` (més eficient amb milers de ports oberts a la vegada).
- [ ] Timeout adaptatiu segons latència observada (en lloc de fix).
- [ ] Reintents en cas de pèrdua de paquet (sobretot rellevant amb UDP).

## Sortida i usabilitat
- [ ] Sortida en JSON/XML (per poder processar-la amb altres eines, com fa `nmap -oX`).
- [ ] Colors a terminal (verd=open, groc=filtered, etc.).
- [ ] Resum final (nombre de ports oberts, temps total, host escanejats).
- [ ] Perfils d'escaneig predefinits (ràpid: top-100 ports; complet: 1-65535).
- [ ] **Selector de tipus d'escaneig** (decidit): flag per defecte (`-s connect|syn|...`, a l'estil nmap `-sT`/`-sS`), i si no es passa cap flag de tipus, caure a un menú interactiu numerat. Només té sentit un cop hi hagi ≥2 tipus d'escaneig implementats (ara mateix només hi ha connect scan) — fer-ho després del SYN scan.
- [ ] Fitxer de configuració (timeouts, workers, llista de ports per defecte).
- [ ] Escanejar múltiples hosts / rangs CIDR a la vegada.

## Robustesa
- [ ] Gestió d'errors de xarxa (host inabastable, DNS que falla) sense petar tot l'escaneig.
- [ ] Logging separat del output principal (per debugar sense embrutar la sortida).
