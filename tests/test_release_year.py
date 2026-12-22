"""The release year: read from tags into Song.year, cached like the rest, and usable in smart playlists by an exact
year, a year range (two lines), or a decade."""

import json
import os

from test_core import FakeAudio, fake_mutagen

from sleeve import smartrules
from sleeve.library import Song, _year, read_song, scan
from sleeve.smartrules import Context, decade_of, evaluate


def test_year_is_read_from_date_year_or_originaldate_tags():
    assert _year({"date": ["2015-03-01"]}) == 2015
    assert _year({"date": ["2015"]}) == 2015
    assert _year({"year": ["1999"]}) == 1999
    assert _year({"originaldate": ["1987-11-02"]}) == 1987
    assert _year({"date": ["unknown"]}) == 0
    assert _year({}) == 0
    assert _year({"date": ["15"]}) == 0                 # not a 4-digit year: left unknown, not misread


def test_scan_reads_year_and_keeps_it_in_the_cache(tmp_path):
    f = tmp_path / "Rock" / "x.mp3"
    f.parent.mkdir()
    f.write_bytes(b"x")
    tags = {"title": ["T"], "date": ["2012-07-04"]}
    s = read_song(f, tmp_path, fake_mutagen({"x.mp3": FakeAudio(tags)}))
    assert s.year == 2012
    cache = tmp_path / "cache.json"
    scan(tmp_path, cache, mutagen_file=fake_mutagen({"x.mp3": FakeAudio(tags)}))
    again = scan(tmp_path, cache, mutagen_file=lambda *a, **k: (_ for _ in ()).throw(AssertionError("read again")))
    assert again[0].year == 2012                        # the second scan used the cache


def test_a_cache_written_before_year_is_read_again_once(tmp_path):
    f = tmp_path / "Rock" / "x.mp3"
    f.parent.mkdir()
    f.write_bytes(b"x")
    st = os.stat(f)
    old = {str(f): {"k": [st.st_mtime_ns, st.st_size],
                     "s": {"path": str(f), "title": "Old", "artist": "A", "album": "B", "genre": "", "length": 1.0,
                           "bitrate": 128, "folder": "Rock", "track": 0, "disc": 0, "rate": 0, "bits": 0, "fmt": ""}}}
    cache = tmp_path / "cache.json"
    cache.write_text(json.dumps(old))
    songs = scan(tmp_path, cache, mutagen_file=fake_mutagen({"x.mp3": FakeAudio({"title": ["New"], "date": ["2001"]})}))
    assert songs[0].title == "New" and songs[0].year == 2001       # re-read, not taken from the year-less entry


def test_decade_of():
    assert [decade_of(y) for y in (2016, 2009, 1965, 1940, 0)] == ["2010s", "2000s", "1960s", "Earlier", ""]


SONGS = [Song("/m/a.mp3", title="A", year=2016), Song("/m/b.mp3", title="B", year=2009),
         Song("/m/c.mp3", title="C", year=1999), Song("/m/d.mp3", title="D", year=0)]
CTX = Context()


def titles(rule):
    return [s.title for s in evaluate(rule, SONGS, CTX, shuffle=False)]


def rule(*lines, match="all"):
    return {"match": match, "sort": "title", "limit": {"by": "none", "value": 0},
            "lines": [{"field": f, "op": o, "value": v} for f, o, v in lines]}


def test_smart_playlist_filters_by_a_single_year():
    assert titles(rule(("year", "is", "2016"))) == ["A"]


def test_smart_playlist_filters_by_a_year_range():
    assert titles(rule(("year", "at_least", "2000"), ("year", "at_most", "2016"))) == ["A", "B"]


def test_smart_playlist_filters_by_decade():
    assert titles(rule(("decade", "is", "2010s"))) == ["A"]
    assert titles(rule(("decade", "is_not", "2010s"))) == ["B", "C", "D"]
    # a song with no year tag never matches a decade line
    assert "D" not in titles(rule(("decade", "is", "2000s"), ("decade", "is", "1990s"), match="any"))


def test_year_and_decade_are_in_the_editor_fields():
    assert smartrules.FIELDS["year"][1] == "number"
    assert smartrules.FIELDS["decade"] == ("Decade", "choice", smartrules.DECADES)
