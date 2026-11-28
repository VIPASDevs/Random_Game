import time
import sys
import random


print("Welcome to the RANDOM SHITTY GAME!")
print(" A random thing I have made")
print("  ALPHA BUILD")
print("   Wrote by Виктор Анатольевич!")
#for testing, disable these prints // introduction


health = 100
attack = random.randint(1, 100)
enemy_attack = random.randint(1, 90)
attack_odds = 5 / 8
enemy_attack_odds = 6 / 8
total1 = health - enemy_attack
total2 = health - attack


if random.random() < enemy_attack:
  print(f"ENEMY ATTACKS: {total1}HP LEFT")
else:
  print(f"PLAYER ATTACKS, {total2}EHP LEFT")
