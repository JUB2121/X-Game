# X-Game

## Demo
Demo Video: https://www.youtube.com/watch?v=SScneaJbHQA

## Github Repository
Github Repo: https://github.com/JUB2121/X-Game

## Description
This project is the final assignment of our programming for digital arts that focuses on Python and its many different libraries that anyone can use to create and design different games and programs. At the beginning of this project, I had a lot of different ideas that were interesting and fun on paper but once trying to implement what I was wanting out of the project, I realized I had  to limit what I was wanting to do and go for something simpler. 

My game consists of three simple levels that get progressively difficult as you complete them. The main goal is to click the x that is present on the screen. This will slowly become more difficult as you progress through the game. The second level introduces projectiles that must be dodged if not, you will start from the beginning of the level. The final level introduces all these ideas into a single level that consists of dodging the projectiles but also trying to press the moving x going across the screen. 

There are some audios and sfx files present in the src file; these are present in the main menu and through the game as you progress. I also imported both random and pygame libraries to build the mainframe of my game and its simple design. I used frames to move the projectiles and the x in both level two and three and stored these values inside a vector value to hold both together as they move. This proved to be the most difficult thing for me because I did not really understand how to make the projectiles bounce away once they hit the corner of the screen. After trying different ways to control values and looking at some forums, I decided on this solution. This meant also tracking the mouse movement so players can understand the boundaries and if their mouse is hitting the projectiles. 

This does not mean that it was a perfect solution because I had to decide on the placement of where these projectiles landed and where our mouse would start. If I could change some of its design, I would have liked more projectiles that had random placement instead of me deciding where they should start. I did this with the X on the screen. As you play, you should notice that every time you play a level or close and open the game, the X will be in a different spot. I wanted this as a principal idea at the beginning of the game because it can give a feeling of anticipation not knowing where the X could spawn. 

If I could improve some of these, I would have liked more design in the background, text and the main menu(s) themselves. Many times, simple things like a character or setting can really bring an environment or idea to life.  I would have also liked to clean more of my code and try to put more complex ideas into their own functions or classes. I did this for the moving x and projectiles but there a lot of other code that definitely could have been sorted or grouped together but in my many attempts to do this, a lot of my code stopped working, so I was a bit overwhelmed on the possibilities I had
