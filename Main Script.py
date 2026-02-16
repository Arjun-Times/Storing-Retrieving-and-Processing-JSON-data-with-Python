import requests
from tkinter import *
from PIL import ImageTk, Image
from Character import Character
from Scrollable import ScrollableFrame

def load_data():
    url = 'https://rickandmortyapi.com/api/character/?page=1'
    response=requests.get(url)
    json_res=response.json()
    json_res_results = json_res['results']

    characters = []

    for i in json_res_results:
        name=i['name']
        gender=i['gender']
        species=i['species']
        origin =i['origin']['name']
        status = i['status']
        image_url = i['image']

        character = Character(name, gender, species, origin, status, image_url)

        characters.append(character)

    return characters

characters = load_data()

root = Tk()
root.title("Rick and Morty")
root.geometry("500x500")
root.update()
root.resizable(0, 0)
scrollable = ScrollableFrame(root)

#first character
for char in characters:
    # creating UI

    list_item_frame = Frame(scrollable.scrollable_frame,border=4, relief=SUNKEN)

    #left frame
    left_frame= Frame(list_item_frame)
    #load image
    photo=ImageTk.PhotoImage(char.get_image())
    image_label = Label(left_frame,image=photo)
    image_label.image = photo
    image_label.pack(fill="both", expand=True)
    left_frame.grid(row=0,column=0,padx=7.5,pady=15)

    #right frame
    right_frame = Frame(list_item_frame)
    right_frame.grid(row=0,column=1,sticky='we')


    #name label
    Label(right_frame, text="Name: "+char.name,font=("Calibri",12), padx=7.5).pack(anchor=W,expand=True)
    Label(right_frame, text="Gender: "+char.gender,font=("Calibri",12), padx=7.5).pack(anchor=W,expand=True)
    Label(right_frame, text="Species: "+char.species,font=("Calibri",12), padx=7.5).pack(anchor=W,expand=True)
    Label(right_frame, text="Origin: "+char.origin,font=("Calibri",12), padx=7.5).pack(anchor=W,expand=True)
    Label(right_frame, text="Status: "+char.status,font=("Calibri",12), padx=7.5).pack(anchor=W,expand=True)

    list_item_frame.pack(fill= X, padx=7.5)

scrollable.pack(fill="both", expand=True)
root.mainloop()


