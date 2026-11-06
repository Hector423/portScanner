import socket
import threading
from unittest.mock import patch

from portscanner import parse_ports, scan_port


def test_parse_ports():
    assert parse_ports("22,80,443") == [22, 80, 443]
    assert parse_ports("1-5") == [1, 2, 3, 4, 5]
    assert parse_ports("1-3,80") == [1, 2, 3, 80]


def test_scan_port_open():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("127.0.0.1", 0))
    server.listen(1)
    port = server.getsockname()[1]

    def accept_once():
        conn, _ = server.accept()
        conn.sendall(b"hello\n")
        conn.close()

    threading.Thread(target=accept_once, daemon=True).start()

    result_port, status = scan_port("127.0.0.1", port, timeout=1)
    server.close()

    assert result_port == port
    assert status.startswith("open")
    assert "hello" in status


def test_scan_port_closed():
    # Reservem un port lliure i el tanquem: a 127.0.0.1 ningú hi escolta,
    # el kernel respon RST immediatament -> closed (sense timeout).
    probe = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    probe.bind(("127.0.0.1", 0))
    port = probe.getsockname()[1]
    probe.close()

    result_port, status = scan_port("127.0.0.1", port, timeout=0.5)
    assert result_port == port
    assert status == "closed"


def test_scan_port_filtered():
    # Simulem un firewall que no respon: forcem socket.timeout sense
    # dependre de xarxa real (fràgil/lent en un entorn de test).
    with patch("socket.socket.connect_ex", side_effect=socket.timeout):
        result_port, status = scan_port("127.0.0.1", 9999, timeout=0.2)
    assert result_port == 9999
    assert status == "filtered"


if __name__ == "__main__":
    test_parse_ports()
    test_scan_port_open()
    test_scan_port_closed()
    test_scan_port_filtered()
    print("ok")
