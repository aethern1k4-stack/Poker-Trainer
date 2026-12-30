<h1 style="font-size: 48px; font-family: 'Courier New''monospace; border-bottom: none; margin-bottom: -12px" align="center">Poker Equity / Odds Trainer</h1> 
 
<div align="center">
    <p>
        <a href="https://github.com/aethern1k4-stack/Poker-Trainer/releases/latest"><img src="https://img.shields.io/badge/version-0.0.1-blue?style=flat-square" alt="Version"></a>
        <a href="https://github.com/aethern1k4-stack/Poker-Trainer/blob/master/LICENSE"><img src="https://img.shields.io/badge/license-LICENSE-green?style=flat-square" alt="License"></a>
        <a href="https://github.com/aethern1k4-stack/Poker-Trainer/releases"><img src="https://img.shields.io/badge/downloads-0%2B-orange?style=flat-square" alt="Downloads"></a>
    </p>
    <p style="margin-top: -12px">
        <a href="https://github.com/aethern1k4-stack/Poker-Trainer/#readme">Documentation</a> · <a href="https://github.com/aethern1k4-stack/Poker-Trainer/releases/latest">Live Demo</a> · <a href="https://github.com/aethern1k4-stack/Poker-Trainer/issues">Report Bug</a>    </p>
</div>

## About 
>This is a tool that can be used to estimate wether to call or fold how much to bet odds on winning and similiar outputs based on your hand the board cards what percentage of good (or bad) hands the opponents play, pot size, your existing bet. It then takes those values and runs a monte carlo simulation - one million times - it then out puts a chance off winning losing and similiar stats as a percentage. If no cards are on the board or only flop or only turn cards are on the board (first 3 or 4 or none) the program will outpput a quite accurate estimate of odds of winning and losing as well as what your bets should be. However, it becomes very accurate if all 5 board cards are out i.e the river card is also out and stastically if this was used to play poker you would make money i n the long run (I think). I should also mention this is illegal to use in casinos so don't try it in there :D. Apart from that this tool should be fine to use anywhere a web frontend is yet to come so keep an eye out for that ig.


## Simple / Basic Installation

1. Download just the pokerequity.exe from this repository. This is the lighter shade file shown below called pokerequity.exe.

![alt text](image.png)


2. Next go to the location you downloaded it to - this could be your dowloads folder or wherever your files normally are set to download (for me i have it downloaded in the folder below).

![alt text](image-1.png)


3. Double click the program file and a menu should open - see below.

![alt text](image-2.png) 

4. From then on just follow instructions given :p- simple as.



## Installation 
<div style="height: 1px; width: 100%;"></div> 
 
1. <p style="color: #000000aa; margin-left: 4px;">Clone the github repo and download all the files.</p>
 
``` 
git clone https://github.com/aethern1k4-stack/Poker-Trainer.git 
``` 

2. <p style="color: #000000aa; margin-left: 4px;">Go to project cloned folder.</p>
 
``` 
cd Poker-Trainer
``` 
<p style="color: #000000aa; margin-left: 4px;">If your repo cloned to a different location enter the path of that location instead of Poker-Trainer e.g. cd </p>
 
3. <p style="color: #000000aa; margin-left: 4px;">Run the tool file in orginal terminal or editor terminal.</p>
 
``` 
.\test\pokerequity.exe
``` 
 
## Features 
_**This program is a tool where you input:**_ 
  - Your Cards
  - The Board Cards
  - Opponent Count
  - Percentage of high cards played
  - The Pot size
  - Your bet
 
_**It outputs:**_ 
  - Your odds of winning
  - Your odds of losing
  - Your odds of getting a draw (with another player)
  - Wether calling/betting was profitable or not.
  
_**Things that cause it to stop:**_
  - An impossible card (i.e "14s" or "km" or similiar)
  - Cards are repeated
  - Wrong number of board cards - 1, 2, or >5
  - Currently it does this silently
  - This is an issue ^

_**Processes that run:**_
  - Loads hands from ranking.json or builds it and saves it
  - Building and saving ranking.json takes longer than just loading hands from it
  - Runs monte carlo and finds exact values if the river card is present
  - Or runs monte carlo and finds values when theres more uncertainties
  - Monte carlo runds 1000000 runs btw js so you know u can change by change the numers in the function declaration
  - Answer will change every time you run it because BUZZWORD -""ITS RANDOM""

## Usage 
> <p style="color: #000000ba; margin-left: -4px;">Below are the steps in and how the tool loads. You can do this via terminal or double clicking the PokerEquity.exe file after downloading it. Only windows for now.</p> 
 
``` 
>> .\test\pokerequity.exe
Type this in terminal after entring the location of the .exe file. However, I reccomend that for the easiset method possible just lcick on the pokerequity.exe file instead and it wall take you to terminal.
``` 
 
``` 
Just follow the intructions given by the program one - by - one. Its quite simple.
``` 


## Examples of Tool in use --> 
**Terminal use of file when correct values are entered into the inouts and when the file is exited at the end of use.**
Below you can also see the monte carlo results outputted as well it evaluating bet and call and eq output. 
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px"> 
<img width="435" height="226" alt="PassWithExit" src="https://github.com/user-attachments/assets/146ee78a-bf68-493c-9921-16e01c2a509f" />
<img width="472" height="382" alt="RepeatedIncorrectEntryWithReplay" src="https://github.com/user-attachments/assets/895aad35-4fb3-4e23-91d7-2c8cb34a1ba8" />


## Workflow 
> This shows on what goes on under the hood per single run. 
<br /> 
 
```mermaid
sequenceDiagram
    evaluato.py->>lookup.py: loads lookup tables
    evaluato.py->>montecarloequity.py: fetches deck and card input
    montercarloequity.py->>nrequity.py: feeds card and deck inputs into main fast algo
    nrequity.py<<->>ranking.json: creates and transfers hand rankings
    nrequity.py->>pokerequity.exe: bundles all files into .exe
    lookup.py->>nrequity.py: uses lookup table in fast algorithm
``` 
 
## Credits
This readme template layout and standard was generated by the tool MakeDoc by thatfunnyred.
The link is - "https://github.com/thatfunnyred/makedoc".

## License 
This is free software: you can redistribute it and/or modify it under the terms of the **MIT** License. A copy of this license is provided in `LICENSE.md`. 

AI usage statement: AI was not fundamentally used to code this and was used as part of VSCODEs suggestive and autocorrect software. I am a beginner and the only other way AI   was used was to find websites that have a load of code tutorials and exampoles of styles in use and so on the ai was used to find the links, eveything opther than this was done by me. (same as all my other software projs.)

All commits staged thru VScode.

This project is complteted for now but I might come back to it later so keep an eye out :D --->