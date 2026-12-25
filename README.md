# Stiche Ansagen

[Stiche Ansagen](https://de.wikipedia.org/wiki/Stiche-Raten) is a card game.
The goal of this app is to make it as simple as possible to track the progress of a game of Stiche Ansagen.
You can run it from the command line or in the browser.

Try the browser version [here](http://gregorriegler.com/stichansagen/?p=Player1&p=Player2)

## Good to Know

- The url is your savegame. As you track the games progress, the url will change and be saved to your browser history.
- It does not need a server and runs completely in the browser.
- Numbers are entered with an on-screen keypad from 0 to 10. On a computer the digit keys work too, `x` is 10 and backspace is undo. In the url a 10 is saved as `X`.
- The games logic is separated from UI and is well tested. This should make it easy to extend and add functionality.
- The game is written in python and uses pyscript with webassembly to run in the browser.