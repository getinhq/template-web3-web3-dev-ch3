from src.hash_table import HashTable

def test_ops():
    ht = HashTable()
    ht.insert('a', 1)
    assert ht.get('a') == 1
    ht.delete('a')
    assert ht.get('a') is None
