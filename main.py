
from pyscript import display, document

def collecting_data(e):
    document.getElementById("out").innerHTML = ""
    name = document.getElementById("name").value
    age = document.getElementById("age").value
    school = document.getElementById("school").value

    display(f"My name is {name} i'm {age} years old, and I'm from {school}", target="out")
