# portscanner

Escàner de ports TCP (connect scan) amb banner grabbing i concurrència via threads.

## Ús

```sh
python3 portscanner.py <host> [-p PORTS] [-t TIMEOUT] [-w WORKERS] [--json]
```

- `-p, --ports` — ex: `22,80,443` o `1-1000` (per defecte `1-1024`)
- `-t, --timeout` — timeout per port en segons (per defecte `0.5`)
- `-w, --workers` — threads concurrents (per defecte `200`)
- `--json` — sortida en JSON (`ports` + `resum`) en lloc de text

### Exemple

```sh
python3 portscanner.py 192.168.1.1 -p 1-1000 --json
```

## Tests

```sh
python3 test_portscanner.py
```

Idees pendents a [`coses_a_afegir.md`](coses_a_afegir.md).
