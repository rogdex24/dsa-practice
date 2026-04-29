import pytest


from graph.tries.word_matcher import Trie, pre_process


def test_insert_and_search_exact_words():
    trie = Trie()
    trie.insert("computer")
    trie.insert("compute")

    assert trie.search("computer") is True
    assert trie.search("compute") is True
    assert trie.search("comp") is False  # prefix only, not a full word
    assert trie.search("computers") is False


def test_starts_with_prefix_queries():
    trie = Trie()
    trie.insert("am")
    trie.insert("ammo")

    assert trie.starts_with("a") is True
    assert trie.starts_with("am") is True
    assert trie.starts_with("amm") is True
    assert trie.starts_with("ammo") is True
    assert trie.starts_with("ammonia") is False
    assert trie.starts_with("z") is False


def test_autocomplete_includes_words_and_longer_extensions():
    trie = Trie()
    trie.insert("am")
    trie.insert("ammo")
    trie.insert("amp")

    results = set(trie.autocomplete("am"))
    assert results == {"am", "ammo", "amp"}

def test_autocomplete_missing_prefix_is_empty_list():
    trie = Trie()
    trie.insert("am")
    trie.insert("ammo")

    assert trie.autocomplete("z") == []


def test_autocomplete_empty_prefix_returns_all_words():
    trie = Trie()
    trie.insert("am")
    trie.insert("ammo")
    trie.insert("amp")

    assert set(trie.autocomplete("")) == {"am", "ammo", "amp"}


def test_autocomplete_is_case_sensitive():
    trie = Trie()
    trie.insert("The")
    trie.insert("there")

    assert set(trie.autocomplete("Th")) == {"The"}
    assert set(trie.autocomplete("th")) == {"there"}


def test_pre_process_splits_on_whitespace():
    trie = Trie()
    pre_process(trie, "I  am\tthe\ncomputer")

    assert trie.search("I") is True
    assert trie.search("am") is True
    assert trie.search("the") is True
    assert trie.search("computer") is True


def test_search_is_case_sensitive():
    trie = Trie()
    pre_process(trie, "The the")

    assert trie.search("The") is True
    assert trie.search("the") is True
    assert trie.search("THE") is False


def test_empty_string_behavior_is_reasonable():
    trie = Trie()

    assert trie.search("") is False
    assert trie.starts_with("") is True  # empty prefix always matches
    assert trie.autocomplete("") == []  # empty trie => no words

