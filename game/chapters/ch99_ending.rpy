## The script stops at Xanna's "There's no way". Everything here is ADDED: a
## "to be continued" card and the credits. New scenes go in their own chapter
## before this one.

label ch99_ending:
    $ music("credits")
    scene black with dissolve
    centered "{size=100}TO BE CONTINUED{/size}"

## The music licences require these credits, so keep them.
## EDIT ME: names and the message to Matthew.
label credits:
    centered "{size=50}Starring{/size}\n\nMatthew\nDon\nJaya\nXanna\nDuku\nMonstrous Professor Fraud\nand Spider Man, whoever he is"
    centered "{size=50}Music{/size}\n{size=26}from OpenGameArt.org\n\n\"Baby Bear\" by congusbongus (CC BY 4.0)\n\"Dirty Sexy Sax\" by 3xBlast (CC BY-SA 3.0)\n\"Look on the Bright Side\" by Purrple Cat (CC BY 4.0)\n\"Gaming Fight\" by CHAKRA (MELORAW), meloraw.com (CC BY 4.0)\n\"Fairy Lights (Troubadour)\" by glitchart and troubadour (CC0){/size}"
    centered "{size=70}Merry Christmas, Matthew!{/size}\n\nLove, Don"
    return
