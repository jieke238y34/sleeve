"""Write tags (title, artist, album, genre, year) with mutagen's easy interface."""
FIELDS = ("title", "artist", "album", "genre", "year")
_TAG_KEY = {"year": "date"}        # year is read back out of 'date' too (see library._year)


def write_tags(path, mutagen_file=None, **values):
    "Set the given fields. Returns the list of fields written. Raises on files mutagen cannot open."
    if mutagen_file is None:
        from mutagen import File as mutagen_file
    audio = mutagen_file(str(path), easy=True)
    if audio is None:
        raise ValueError("unsupported or unreadable file")
    if audio.tags is None:
        audio.add_tags()
    done = []
    for k, v in values.items():
        if k not in FIELDS:
            continue
        v = "" if v is None else str(v).strip()
        key = _TAG_KEY.get(k, k)
        if v:
            audio.tags[key] = v
        elif key in audio.tags:
            del audio.tags[key]
        done.append(k)
    audio.save()
    return done
