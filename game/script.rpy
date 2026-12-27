## The game starts here. Chapters play in the order they are called.
##
## To add more story: create game/chapters/ch06_whatever.rpy containing
## "label ch06_whatever:" and ending in "return", then call it below,
## before ch99_ending.

label start:
    call ch01_csus_room
    call ch02_frauds_class
    call ch03_wreck_room
    call ch04_climax
    call ch05_curb
    ## New chapters go here.
    call ch99_ending
    return
