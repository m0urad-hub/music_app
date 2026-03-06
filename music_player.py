from pygame import mixer 
import os
mixer.init()
print(os.listdir("song"))
song_name=input("chose song name:")
def search(song_name):
    song_path="song/"+song_name+".wav"
    return song_path
    
def playsong():
    mixer.music.load(search(song_name))
    mixer.music.play()
while True :
    action=input(">> ")
    if action =="play"and os.path.exists(search(song_name)):
        print("song is playing ..... ")
        playsong()
    elif action== "stop" :
        mixer.music.stop()
    elif action=="pause":
        mixer.music.pause()
    elif action=="resume":
        mixer.music.unpause()
    elif action=="exit":
        mixer.music.stop()
        break
    else :
        print("unvalid action")

    