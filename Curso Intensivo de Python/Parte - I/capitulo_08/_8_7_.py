def make_album(artist, album, faixas=None):
    """Return a dictionary of information about an album."""
    if faixas:
        album_dict = {
            'artist': artist.title(),
            'album': album.title(),
            'feixas': faixas,
        }
    else:
        album_dict = {
            'artist': artist.title(),
            'album': album.title(),
    }
    return album_dict

print(make_album('metallica', 'ride the lightning'))
print(make_album('beethoven', 'ninth symphony', faixas=9))
print(make_album('willie nelson', 'red-headed stranger', faixas=12))