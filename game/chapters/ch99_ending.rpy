## The script stops at Xanna's "There's no way". Everything here is ADDED: a
## "to be continued" card and the credits. New scenes go in their own chapter
## before this one.

label ch99_ending:
    $ music(None)
    scene black with dissolve
    centered "{size=100}TO BE CONTINUED{/size}"

## EDIT ME: names and the message to Matthew.
label credits:
    centered "{size=50}Starring{/size}\n\nMatthew\nDon\nJaya\nXanna\nDuku\nMonstrous Professor Fraud\nand Spider Man, whoever he is"
    centered "{size=70}Merry Christmas, Matthew!{/size}\n\nLove, Don"
    return
