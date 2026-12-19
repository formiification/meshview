"""mqtt.skip_portnums accepts port names and numbers and ignores invalid entries."""

from meshtastic.protobuf.portnums_pb2 import PortNum
from meshview import mqtt_reader


def parse(monkeypatch, value):
    monkeypatch.setitem(mqtt_reader.CONFIG, "mqtt", {"skip_portnums": value})
    return mqtt_reader._parse_skip_portnums()


def test_names_and_numbers(monkeypatch):
    assert parse(monkeypatch, "MAP_REPORT_APP, 67 ,0x47") == {
        PortNum.MAP_REPORT_APP,
        PortNum.TELEMETRY_APP,
        PortNum.NEIGHBORINFO_APP,
    }


def test_empty_and_invalid(monkeypatch):
    assert parse(monkeypatch, "") == set()
    assert parse(monkeypatch, " , NO_SUCH_APP, 7x, 999") == set()
