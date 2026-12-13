# My Hardware Project - Problem 2



My laptop was slow. I asked ChatGPT "Can I add RAM?" It said 16GB.
But how does it know? It was guessing.

I thought - why guess? Why not open Task Manager and check really?
So I made an assistant which first checks my laptop, then answers.


1. I ask - "How much RAM do I have?"
2. My code checks only safe commands - free, lscpu, lsblk. Nothing else.
3. It makes answer simple - "You have 16GB, 1 slot free"
4. If it does not know, it says "I don't know". It does not guess.



I did not allow user to type any command. Only my 5 safe commands can run.
I did not use shell=True because that is dangerous.
My code runs only on my laptop, no internet.

## How to Run

python hardware_assistant.py

## What I learnt

I learnt that AI should not guess hardware. It should check first.
And if it doesn't know, saying "I don't know" is better than wrong answer.