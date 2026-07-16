import os

vp = "I am varun Learning python"

filepath = os.path.join(os.path.dirname(__file__), "v1.txt")
v = open(filepath, "w")
v.write(vp)
v.flush()
v.close()
print(f"File written to: {filepath}") 
