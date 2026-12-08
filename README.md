# X-Game

## Demo
Demo Video: https://www.youtube.com/watch?v=SScneaJbHQA

## Github Repository
Github Repo: https://github.com/JUB2121/X-Game

## Description
This project is the final assignment of our programming for digital arts that focused on python and its many different libaries that anyone can use to create and desgin different games and programs. At the beginning of this project, I had a lot of differernt
ideas that were intresting and fun on paper but once trying to implimete what I was wanting out of the project, I realaized I had 
to limit what I was wanting to do and go for something simpler.

My game consits of three simple levels that get progessivly difficult as you complete them. The main goal is to click the x that is
present in the screen. This will slowly get more difficult as you progess through the game. The second level introduces projectiles
that must be dodged if not, you will start from the beginning of the level. The final level introduces all these ideas into a single level that conists of dogind the projectiles but also trying to press the moiving x going across the screen.

There are some audio and sfx files present in the src file, these are present in the main menu and throught the game as you progess through the game. I also imported both the random and pygame libaries to build the mainframe of my game and its simple design. I used frames to move the projectiles and the x in both level two and three and stored these values insde a vector value to hold both of them togther as they move. This proved to be the most difficult thing for me because I did not really understand how to make the projectiles bounce away once they hit the corner of the screen. After trying different ways to control values and looking at some formus, I decided on this solution. This meant also tracking the mouse movement so players can understand the boundaries and if there mouse is hitting the projectiles.

This does not mean that it was a perfect solution because I had to decided on the placement of where these projectiles landed and where our mouse would start. If I could change some of its desgin, I would have liked more projectiles that had random placement instead of me decideing where they should start. I did this with the X in the screen, as you play, you should notice that everytime you play a level or close and open the game, the X will be in a different spot everytime. I wanted this as a princple idea at the beginning of the game because it can give a feeling of antipicaiton not knowing where the X could spawn.

If I could improve some of these, I would have like more desgin in the background, text and the main menu(s) themsevels. Many times, simple things like a character or setting, can really bring an environment or idea to life.  I would have also liked to clean more of my code and try to put more complex ideas into there own functions or classe(s). I did this for the moving x and projectiles but there a lot of other code that definitly could have been sorted or grouped together but in my many attempents to do this, a lot of my code stop working, so I was a bit overwhelemed on the possiblites I had.