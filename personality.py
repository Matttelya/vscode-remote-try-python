#-----------------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License. See LICENSE in the project root for license information.
#-----------------------------------------------------------------------------------------

from flask import Flask
app = Flask(__name__)
import sys
import time
@app.route("/")
def hello():
    return app.send_static_file("index.html")

print("hello world")
name=input("hello, what is your name?    ")
if name=="matthew":
    print("whats popping father?")
else:
    print("hello "+name+"!")
time.sleep(2)
print("")
time.sleep(.5)
print("")
time.sleep(.5)
print("this first portion of the quiz is taken on a scale of 1 to 5")
print("1 being not relatable, 5 being very relatable")
time.sleep(3)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
time.sleep(.5)
print("I tend to like new experiences")
question=input("")

if question=="1":
    openness=+1

elif question=="2":
    openness=+2

elif question=="3":
    openness=+3

elif question=="4":
    openness=+4

elif question=="5":
    openness=+5

else:
    print("Invalid input, Error.")
    sys.exit
time.sleep(.5)
print('great!')
time.sleep(.5)
print('')
time.sleep(.5)
print('uhh, next question i guess?')
time.sleep(.5)
print("")
time.sleep(.5)
print('')
time.sleep(.5)
print("I feel anxious often")
question2=input("")

if question2=="1":
    neuroticism=+1

elif question2=="2":
    neuroticism=+2

elif question2=="3":
    neuroticism=+3

elif question2=="4":
    neuroticism=+4

elif question2=="5":
    neuroticism=+5

else:
    print("Invalid input, Error.")
    sys.exit

print (str(neuroticism))
print (str(openness))