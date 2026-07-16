def make_album(artist, album, faixas=None):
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

active = True
while active:
    print("\nPlease tell me the artist and album:")
    print("(enter 'q' at any time to quit)")

    artist = input("Artist: ")
    if artist == 'q':
        break

    album = input("Album: ")
    if album == 'q':
        break

    album = make_album(artist, album)
    print(album)

    print("\nDo you want to enter another album?")
    repeat = input("yes or no: ")
    if repeat == 'no':
        active = False