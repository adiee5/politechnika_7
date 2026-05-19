import pytest
from src.models import Parameters
from src.manager import Manager

def test_blacklist_model_exists():
    """Wymusza na Osobie 1 stworzenie modelu BlacklistEntry"""
    from src.models import BlacklistEntry
    
    entry = BlacklistEntry(name="Jan Kowalski", reason="Zadłużenie")
    
    assert entry.name == "Jan Kowalski"
    assert entry.reason == "Zadłużenie"

def test_is_tenant_blacklisted():
    """Wymusza na Osobie 1 stworzenie metody is_tenant_blacklisted"""
    manager = Manager(Parameters())
    
    class DummyEntry:
        def __init__(self, name, reason):
            self.name = name
            self.reason = reason
            
    manager.blacklist = [DummyEntry("Jan Kowalski", "Zadłużenie")]
    
    assert manager.is_tenant_blacklisted("Jan Kowalski") is True
    assert manager.is_tenant_blacklisted("Adam Nowak") is False