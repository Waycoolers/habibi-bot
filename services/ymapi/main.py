import os

from yandex_music import Client

# без авторизации недоступен список треков альбома
TOKEN = 'y0__wgBEJHkmrwDGN74BiDIiLiHGIULkk9lpXf1wlE289DKbPexVVfs'
# ALBUM_ID = 2832563

client = Client(TOKEN).init()

print(client.me)
print()

pl = client.users_playlists_insert_track(1008, 88900923, 17369249, user_id=931574289, revision=45)