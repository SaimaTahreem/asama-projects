# My Asama Project - Problem 1

Problem 1: Social Network for AI Agents

## What I thought

When I first read the question, I thought of a WhatsApp group.
If Swiggy says "Diwali offer 25% off", who should get this message?

I thought PhonePe should get it, because if people order food, they will pay on PhonePe. So PhonePe also gets benefit.
Bajaj should not get it, bike has nothing to do with food offer.
Zomato should not get it, because Zomato is competitor of Swiggy.

So I made my project on this idea - who gets benefit?

## My Rules

1. Both-Win Rule - I send message only if both get benefit. Example Swiggy + PhonePe.
2. Competitor Rule - I never send to competitor. Example Swiggy to Zomato - no.
3. Trust Score - If trust is less than 50, I block that post. I gave Swiggy 90.

## How to Run

python asama_human.py

## What happens when I run

Swiggy posts Diwali 25% off.
Then PhonePe and HDFC get message, Bajaj and Zomato don't get.
PhonePe replies - Extra Rs.50 cashback.
HDFC replies - Extra 10% off.

## What I learnt

I learnt that we should not send message to everyone. We should think who really needs it.

