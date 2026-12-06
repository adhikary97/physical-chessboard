# Physical Chessboard Prototype

We're building a physical board for playing on Chess.com. Moving a piece on the board should submit the player's move to their online game. The device should also indicate the opponent's reply so the player can update the position on the board.

## Current prototype

Run `python3 metrics.py` to fetch public daily, rapid, blitz and bullet ratings and win/loss/draw records for parasadhikary. Pass another username as an argument to look up that player. Requires Python 3.6+ and an internet connection. No dependencies or API key required.

## Next milestone

Translate physical piece movements into chess moves, then use approved Connected Board access to send player moves and receive opponent replies. Hardware sensing and live game integration are planned.
